"""Track the first frame's jewellery as a rigid layer over the Kling zoom."""

import subprocess
from pathlib import Path

import cv2 as cv
import imageio_ffmpeg
import numpy as np


WIDTH = 1920
HEIGHT = 1080
FACE_REGION = (1170, 25, 1420, 295)


def frames(path):
    capture = cv.VideoCapture(str(path))
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                return
            yield cv.resize(frame, (WIDTH, HEIGHT), interpolation=cv.INTER_CUBIC)
    finally:
        capture.release()


def track_face(path, reference):
    """Fit a single scale, position and rotation using fur and facial landmarks."""
    detector = cv.SIFT_create(nfeatures=2600, contrastThreshold=0.02)
    mask = np.zeros((HEIGHT, WIDTH), dtype=np.uint8)
    left, top, right, bottom = FACE_REGION
    mask[top:bottom, left:right] = 255
    mask[115:184, 1255:1405] = 0
    keys, descriptors = detector.detectAndCompute(cv.cvtColor(reference, cv.COLOR_BGR2GRAY), mask)
    matcher = cv.BFMatcher()
    poses = []
    support = []
    for frame_number, frame in enumerate(frames(path)):
        candidates, data = detector.detectAndCompute(cv.cvtColor(frame, cv.COLOR_BGR2GRAY), None)
        matches = [a for a, b in matcher.knnMatch(descriptors, data, k=2) if a.distance < 0.75 * b.distance]
        fixed = np.float32([keys[hit.queryIdx].pt for hit in matches])
        moving = np.float32([candidates[hit.trainIdx].pt for hit in matches])
        pose, inliers = cv.estimateAffinePartial2D(fixed, moving, ransacReprojThreshold=3)
        if pose is None or int(inliers.sum()) < 20:
            raise RuntimeError(f"Insufficient facial detail to track frame {frame_number}")
        poses.append(pose)
        support.append(int(inliers.sum()))
    if len(poses) != 121:
        raise RuntimeError(f"Expected the 121 frame Kling source, received {len(poses)} frames")
    print(f"Tracked {len(poses)} frames using at least {min(support)} facial landmarks per frame")
    poses = np.asarray(poses)
    padded = np.pad(poses, ((2, 2), (0, 0), (0, 0)), mode="edge")
    return sum(weight * padded[i:i + len(poses)] for i, weight in enumerate((1, 2, 3, 2, 1))) / 9


def make_overlay(reference):
    left, top = 1240, 92
    right, bottom = 1419, 205
    layer = reference[top:bottom, left:right].astype(np.float32)
    mask = np.zeros(layer.shape[:2], dtype=np.float32)
    # This outline surrounds the complete chain and four drop silhouettes.
    polygon = np.array([
        (176, 82), (214, 99), (262, 137), (311, 151), (366, 153),
        (412, 140), (461, 108), (480, 192), (437, 203),
        (431, 234), (380, 240), (338, 230), (334, 248),
        (279, 250), (273, 215), (223, 211), (216, 152), (179, 122),
    ], dtype=np.float32)
    polygon /= 2
    polygon += [1170 - left, 65 - top]
    cv.fillPoly(mask, [polygon.round().astype(np.int32)], 1)
    mask = cv.GaussianBlur(mask, (0, 0), 1.6)
    alpha = mask[..., None]
    return np.concatenate((layer * alpha, alpha), axis=2), (left, top)


def composite(path, output, poses, overlay, origin):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    command = [
        ffmpeg, "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "bgr24",
        "-video_size", f"{WIDTH}x{HEIGHT}", "-framerate", "24", "-i", "pipe:0",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(output),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        try:
            for frame, pose in zip(frames(path), poses, strict=True):
                transform = pose.copy()
                transform[:, 2] += pose[:, :2] @ origin
                patch = cv.warpAffine(overlay, transform, (WIDTH, HEIGHT), flags=cv.INTER_LINEAR)
                alpha = patch[:, :, 3:]
                frame = np.clip(frame * (1 - alpha) + patch[:, :, :3], 0, 255).astype(np.uint8)
                encoder.stdin.write(frame.tobytes())
        finally:
            encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("Could not encode the tracked jewellery shot")


def main():
    directory = Path(__file__).resolve().parent
    source = directory / "horse-amethyst-kling4-source.mp4"
    updated = directory / "horse-amethyst-kling4-zoom.mp4"
    images = frames(source)
    reference = next(images)
    images.close()
    poses = track_face(source, reference)
    overlay, origin = make_overlay(reference)
    composite(source, updated, poses, overlay, origin)
    subprocess.run([
        imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-ss", "4.92",
        "-i", str(updated), "-frames:v", "1", "-update", "1", str(directory / "last-frame.png"),
    ], check=True)


if __name__ == "__main__":
    main()
