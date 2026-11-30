import AVFoundation
import CoreImage
// macOS joiner. Build: swiftc -O -suppress-warnings -o join_reel join_reel.swift
// Usage: ./join_reel <out.mp4> <clip1> <bg1> [<clip2> <bg2> ...]
let a = CommandLine.arguments
let out = URL(fileURLWithPath: a[1])
let comp = AVMutableComposition()
let vt = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
let at = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
var cursor = CMTime.zero
var starts: [Double] = []
var backgrounds: [CIImage] = []
var ranges: [CMTimeRange] = []
var i = 2
while i + 1 < a.count {
    let asset = AVURLAsset(url: URL(fileURLWithPath: a[i]))
    let v = asset.tracks(withMediaType: .video).first!
    let range = v.timeRange
    try vt.insertTimeRange(range, of: v, at: cursor)
    if let s = asset.tracks(withMediaType: .audio).first {
        let ar = CMTimeRange(start: .zero, duration: CMTimeMinimum(s.timeRange.duration, range.duration))
        try at.insertTimeRange(ar, of: s, at: cursor)
    }
    starts.append(cursor.seconds)
    ranges.append(CMTimeRange(start: cursor, duration: range.duration))
    backgrounds.append(CIImage(contentsOf: URL(fileURLWithPath: a[i + 1]))!)
    cursor = cursor + range.duration
    i += 2
}
// video window: x 94, top 882, 892 x 668 (Core Image origin is bottom-left)
let canvas = CGRect(x: 0, y: 0, width: 1080, height: 1920)
let window = CGRect(x: 94, y: 1920 - 882 - 668, width: 892, height: 668)
let base = AVMutableVideoComposition(asset: comp) { req in
    let t = req.compositionTime.seconds + 0.001
    var k = 0
    for (n, s) in starts.enumerated() where t >= s { k = n }
    let src = req.sourceImage
    let e = src.extent
    let scale = max(window.width / e.width, window.height / e.height)
    let scaled = src.transformed(by: CGAffineTransform(translationX: -e.minX, y: -e.minY))
        .transformed(by: CGAffineTransform(scaleX: scale, y: scale))
    let dx = window.midX - e.width * scale / 2
    let dy = window.midY - e.height * scale / 2
    let placed = scaled.transformed(by: CGAffineTransform(translationX: dx, y: dy)).cropped(to: window)
    req.finish(with: placed.composited(over: backgrounds[k]).cropped(to: canvas), context: nil)
}
let vc = base.mutableCopy() as! AVMutableVideoComposition
vc.renderSize = canvas.size
vc.frameDuration = CMTime(value: 1, timescale: 25)
// short audio fades at every cut so the joins do not click
let mix = AVMutableAudioMix()
let p = AVMutableAudioMixInputParameters(track: at)
let fade = CMTime(seconds: 0.2, preferredTimescale: 600)
for r in ranges {
    p.setVolumeRamp(fromStartVolume: 0, toEndVolume: 1, timeRange: CMTimeRange(start: r.start, duration: fade))
    p.setVolumeRamp(fromStartVolume: 1, toEndVolume: 0, timeRange: CMTimeRange(start: r.end - fade, duration: fade))
}
mix.inputParameters = [p]
try? FileManager.default.removeItem(at: out)
let ex = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetHighestQuality)!
ex.outputURL = out
ex.outputFileType = .mp4
ex.videoComposition = vc
ex.audioMix = mix
ex.shouldOptimizeForNetworkUse = true
let done = DispatchSemaphore(value: 0)
ex.exportAsynchronously { done.signal() }
done.wait()
if ex.status != .completed { print("FAILED", ex.error as Any); exit(1) }
print("exported", out.path, comp.duration.seconds)
