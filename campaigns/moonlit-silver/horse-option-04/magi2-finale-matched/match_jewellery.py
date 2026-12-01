"""Track two corrected product regions over the existing MAGI-2 finale."""

from pathlib import Path
import subprocess
import sys

import cv2 as cv
import imageio_ffmpeg
import numpy as np


# Tracking region and replacement region in the 1672 × 941 ensemble reference.
REGIONS = (
    ((375, 633, 504, 801), (390, 650, 478, 773)),
    ((925, 671, 1048, 814), (944, 725, 1025, 765)),
)


def make_region(original, corrected, tracker, replacement):
    height, width = original.shape[:2]
    scale = np.array([width / 1672, height / 941] * 2)
    x0, y0, x1, y1 = np.round(np.array(tracker) * scale).astype(int)
    a0, b0, a1, b1 = np.round(np.array(replacement) * scale).astype(int)
    original_local = original[y0:y1, x0:x1]
    corrected_local = corrected[y0:y1, x0:x1].astype(np.float32)
    shape = original_local.shape[:2]
    alpha = np.zeros(shape, np.float32)
    alpha[b0 - y0:b1 - y0, a0 - x0:a1 - x0] = 1
    alpha = cv.GaussianBlur(alpha, (0, 0), 3)
    mask = np.full(shape, 255, np.uint8)
    mask[alpha > .2] = 0
    rgba = np.dstack((corrected_local * alpha[..., None], alpha))
    return (x0, y0, x1, y1), cv.cvtColor(original_local, cv.COLOR_BGR2GRAY), mask, rgba


def main():
    source, still, output = map(Path, sys.argv[1:])
    capture = cv.VideoCapture(str(source))
    ok, original = capture.read()
    if not ok:
        raise RuntimeError("Could not decode the original MAGI-2 finale")
    height, width = original.shape[:2]
    corrected = cv.resize(cv.imread(str(still)), (width, height), interpolation=cv.INTER_LANCZOS4)
    regions = [make_region(original, corrected, *region) for region in REGIONS]
    transforms = [np.eye(2, 3, dtype=np.float32) for _ in regions]
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    with subprocess.Popen([
        ffmpeg, "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "bgr24",
        "-video_size", f"{width}x{height}", "-framerate", "25", "-i", "pipe:0", "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(output),
    ], stdin=subprocess.PIPE) as encoder:
        frame = original
        frames = 0
        try:
            while ok:
                for index, (coords, reference, mask, rgba) in enumerate(regions):
                    x0, y0, x1, y1 = coords
                    local = frame[y0:y1, x0:x1]
                    gray = cv.cvtColor(local, cv.COLOR_BGR2GRAY)
                    try:
                        _, current = cv.findTransformECC(reference, gray, transforms[index].copy(),
                            cv.MOTION_TRANSLATION, (cv.TERM_CRITERIA_COUNT | cv.TERM_CRITERIA_EPS, 35, 1e-4),
                            mask, 3)
                        if np.max(np.abs(current[:, 2])) < 25:
                            transforms[index] = current
                    except cv.error:
                        pass
                    patch = cv.warpAffine(rgba, transforms[index], (x1 - x0, y1 - y0), flags=cv.INTER_LINEAR)
                    local[:] = np.clip(local * (1 - patch[..., 3:]) + patch[..., :3], 0, 255).astype(np.uint8)
                encoder.stdin.write(frame.tobytes())
                frames += 1
                ok, frame = capture.read()
        finally:
            capture.release()
            encoder.stdin.close()
        if encoder.wait() or frames != 75:
            raise RuntimeError(f"Expected a 75-frame corrected shot, got {frames}")


if __name__ == "__main__":
    main()
