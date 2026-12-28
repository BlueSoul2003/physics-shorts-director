"""Check one final MP4 and its optional single-layer SRT files. Requires FFmpeg and ffprobe."""

import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess


def check_srt(path, seconds):
    blocks = re.split(r"\n[ \t]*\n+", path.read_text(encoding="utf-8-sig").strip())
    previous_end = 0
    for index, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or not lines[0].isdigit() or not "".join(lines[2:]).strip():
            raise ValueError(f"{path} cue {index} needs an index, timing and text")
        times = []
        for stamp in lines[1].split("-->"):
            match = re.fullmatch(r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})", stamp.strip())
            if not match:
                raise ValueError(f"{path} cue {index} has invalid timing")
            h, m, s, ms = map(int, match.groups())
            times.append(((h * 60 + m) * 60 + s) * 1000 + ms)
        if len(times) != 2 or not previous_end <= times[0] < times[1] <= round(seconds * 1000):
            raise ValueError(f"{path} cue {index} overlaps, runs backwards or exceeds the video")
        previous_end = times[1]
    return len(blocks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--audio", required=True, choices=("required", "absent"))
    parser.add_argument("--srt", action="append", type=Path, default=[])
    parser.add_argument("--size", help="Expected encoded width x height, e.g. 1080x1920")
    parser.add_argument("--seconds", type=float, help="Expected duration within one frame")
    parser.add_argument("--sha256", help="Expected hash from a previously approved export")
    args = parser.parse_args()
    if args.sha256 and not re.fullmatch(r"[0-9a-fA-F]{64}", args.sha256):
        parser.error("expected 64 hexadecimal characters for --sha256")
    video = str(args.video.absolute())
    probe = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", video])
    streams = json.loads(probe)["streams"]
    pictures = [x for x in streams if x["codec_type"] == "video"]
    tracks = [x for x in streams if x["codec_type"] == "audio"]
    if len(pictures) != 1 or len(tracks) != int(args.audio == "required"):
        parser.error(f"expected one video and audio {args.audio}, found {len(pictures)} video and {len(tracks)} audio")
    picture = pictures[0]
    size = f"{picture['width']}x{picture['height']}"
    seconds = float(picture["duration"])
    frame = 1 / float(Fraction(picture["avg_frame_rate"]))
    if not math.isfinite(seconds) or seconds <= 0 or frame <= 0:
        parser.error("invalid video duration or frame rate")
    if args.size and size != args.size:
        parser.error(f"expected {args.size}, found {size}")
    if args.seconds is not None and not math.isclose(seconds, args.seconds, rel_tol=0, abs_tol=frame):
        parser.error(f"expected {args.seconds} s, found {seconds} s")
    subtitles = [{"file": path.name, "cues": check_srt(path, seconds)} for path in args.srt]
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror",
           "-abort_on", "empty_output_stream", "-i", video, "-map", "0:v:0"]
    if tracks:
        cmd += ["-map", "0:a:0", "-af", "astats=measure_perchannel=none:measure_overall=Peak_level"]
    result = subprocess.run(cmd + ["-f", "null", "-"], stderr=subprocess.PIPE)
    if result.returncode:
        parser.error(result.stderr.decode(errors="replace")[-1200:])
    peak = None
    if tracks:
        peaks = re.findall(rb"Peak level dB:\s*(\S+)", result.stderr)
        peak = float(peaks[-1]) if peaks else None
        if peak is None or not math.isfinite(peak):
            parser.error("audio is silent or no finite sample peak could be measured")
    digest = hashlib.sha256()
    with args.video.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    if args.sha256 and args.sha256.lower() != digest.hexdigest():
        parser.error("the file differs from the approved export")
    print(json.dumps(dict(file=args.video.name, size=size, seconds=seconds, peak_dbfs=peak,
                          subtitles=subtitles, sha256=digest.hexdigest()), ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, ZeroDivisionError) as error:
        raise SystemExit(f"Check failed. {error}")
