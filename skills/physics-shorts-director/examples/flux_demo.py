"""Render an electric flux measurement with Pillow and FFmpeg.

Usage: python flux_demo.py OUTPUT_DIRECTORY
Creates a portrait MP4 with three audible checkpoints and a silent GIF preview.
"""
import argparse
from array import array
from functools import lru_cache
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import wave

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT, FPS = 432, 768, 24
SECONDS = 8
HOLDS = ((0.5, 0), (3.5, 60), (6.5, 90))
BG = "#101215"
INK = "#f5eedf"
MUTED = "#b7b9bc"
GOLD = "#ffbf56"
BLUE = "#81c4f4"


def angle_at(t):
    for start, end, low, high in [(1.1, 3.5, 0, 60), (4.5, 6.5, 60, 90)]:
        if t < start:
            return low
        if t < end:
            u = (t - start) / (end - start)
            return low + (high - low) * u * u * (3 - 2 * u)
    return 90


@lru_cache(maxsize=None)
def font(size):
    return ImageFont.load_default(size=size)


def frame(t):
    angle = angle_at(t)
    rad = math.radians(angle)
    ratio = math.cos(rad)
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    d = ImageDraw.Draw(image)

    def label(x, y, words, size, color=INK):
        for part in re.split(r"([²×])", words):
            if part == "²":
                small = font(max(8, round(size * 0.66)))
                d.text((x, y), "2", font=small, fill=color)
                x += d.textlength("2", font=small)
            elif part == "×":
                side = max(5, round(size * 0.38))
                top = y + round(size * 0.42)
                d.line((x, top, x+side, top+side), fill=color, width=2)
                d.line((x, top+side, x+side, top), fill=color, width=2)
                x += side + 1
            else:
                d.text((x, y), part, font=font(size), fill=color)
                x += d.textlength(part, font=font(size))

    label(32, 48, "ELECTRIC FLUX", 17, GOLD)
    label(30, 80, "Same loop.", 42)
    label(30, 127, "How much field passes?", 30)
    label(32, 180, "View along the electric field", 18, MUTED)
    label(32, 205, "Uniform field 20 N/C   ·   Loop area 1 m²", 15, MUTED)

    cx, cy, radius = 208, 350, 107
    d.ellipse((cx-radius, cy-radius, cx+radius, cy+radius), outline="#56514a", width=2)
    # Orthographic projection of a ring rotating about its vertical diameter.
    rx = radius * ratio
    d.ellipse((cx-rx, cy-radius, cx+rx, cy+radius), fill="#233d50")
    for x in range(58, 370, 25):
        for y in range(225, 485, 25):
            inside = rx > 0.1 and ((x-cx)/rx)**2 + ((y-cy)/radius)**2 < 1
            dot = BLUE if inside else "#343a40"
            d.ellipse((x-2, y-2, x+2, y+2), fill=dot)
    # Use depth to shade the near and far arcs. The camera stays fixed.
    for half, color in ((0, "#a77839"), (1, GOLD)):
        arc = []
        for i in range(97):
            a = (half + i/96) * math.pi - math.pi / 2
            arc.append((cx + rx*math.cos(a), cy + radius*math.sin(a)))
        d.line(arc, fill=color, width=4)
    # Draw a width gauge under the loop, aligned with its projected diameter.
    d.line((cx-rx, 477, cx+rx, 477), fill=BLUE, width=2)
    for x in (cx-rx, cx+rx):
        d.line((x, 472, x, 482), fill=BLUE, width=2)

    d.line((32, 511, 400, 511), fill="#44484d")
    label(32, 525, "Field to normal", 16, MUTED)
    label(224, 525, "Flux  /  N·m²/C", 16, MUTED)
    label(30, 551, f"{angle:.0f}°", 40)
    label(222, 551, f"{20*ratio:.1f}", 40, BLUE)
    d.rounded_rectangle((32, 629, 399, 679), radius=6, outline="#73644c", width=1)
    label(51, 639, "Flux = field × area × cos(angle)", 21)
    if t < 1.1:
        caption = "Face-on: the whole opening counts."
    elif t < 4.5:
        caption = "At 60°, the projection is half as wide."
    else:
        caption = "At 90°, the opening is edge-on."
    label(32, 701, caption, 18)
    return image


def write_audio(path):
    rate = 48000
    samples = array("h", [0]) * (SECONDS * rate)
    for when, _ in HOLDS:
        start = round(when * rate)
        for i in range(round(0.11 * rate)):
            t = i / rate
            # A short onset ramp avoids a discontinuity at each marker.
            amp = 6000 * min(t/0.004, 1) * math.exp(-48*t)
            samples[start+i] = round(amp * math.sin(2*math.pi*740*t))
    if sys.byteorder != "little":
        samples.byteswap()
    with wave.open(str(path), "wb") as sound:
        sound.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        sound.writeframes(samples.tobytes())


def render(folder, sound_handoff=False):
    if not shutil.which("ffmpeg"):
        raise SystemExit("Install FFmpeg and add it to PATH.")
    folder.mkdir(parents=True, exist_ok=True)
    outputs = [folder / "electric-flux.mp4", folder / "electric-flux.gif"]
    if sound_handoff:
        outputs.extend([folder / "picture.mp4", folder / "events.json"])
    if any(p.exists() for p in outputs):
        raise SystemExit("Choose a new output folder to preserve existing previews.")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        write_audio(work / "cues.wav")
        for n in range(SECONDS * FPS):
            frame(n / FPS).save(work / f"{n:03d}.png")
        base = ["ffmpeg", "-v", "error", "-nostdin", "-n", "-framerate", str(FPS),
                "-i", str(work / "%03d.png")]
        subprocess.run(base + ["-i", str(work / "cues.wav"), "-c:v", "libx264",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart",
                       str(work / outputs[0].name)], check=True)
        palette = ("fps=12,scale=324:-1:flags=lanczos,split[a][b];"
                   "[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer")
        subprocess.run(base + ["-filter_complex", palette, "-loop", "0",
                       str(work / outputs[1].name)], check=True)
        if sound_handoff:
            subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-i",
                            str(work / "electric-flux.mp4"), "-map", "0:v:0", "-c:v",
                            "copy", "-an", str(work / "picture.mp4")], check=True)
            events = [{"t": t, "frame": round(t * FPS), "type": "click",
                       "angle_degrees": angle} for t, angle in HOLDS]
            (work / "events.json").write_text(
                json.dumps({"fps": FPS, "events": events}, indent=2) + "\n",
                encoding="utf-8")
        for out in outputs:
            shutil.copyfile(work / out.name, out)


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("output_directory", type=Path)
    args.add_argument("--sound-handoff", action="store_true",
                      help="also export silent picture and timed clicks for a new mix")
    options = args.parse_args()
    render(options.output_directory, options.sound_handoff)
