# Review an episode from the exported picture

## Follow the force

[Play the silent study copy](../examples/incline/incline.en.mp4) · [Traditional Chinese SRT](../examples/incline/incline.zh-Hant.srt) · [English SRT](../examples/incline/incline.en.srt)

The 29-second picture carries English titles and captions. Read the two editable tracks alongside it. Overlaying either file would cover the existing text. To produce a new language edition, start with a clean render and replace the titles, diagram labels and captions together.

Sample these six points at 30 fps. Frame numbers start at zero.

| Seconds | Frame | What the viewer can check |
|---:|---:|---|
| 1 | 30 | A close view establishes the block, the springs and the 9.8 N reading. The ramp is level. |
| 7 | 210 | The wider view reveals the pivot. The cord turns with the ramp, so it adds no force normal to the surface. |
| 10 | 300 | The plane has reached 30°. The weight arrow still points vertically down. Its magnitude stays at 9.8 N. |
| 13 | 390 | At 30°, the force into the plane is 8.5 N. The 4.9 N component points downhill. Keep the words and arrowheads in view together. |
| 21 | 630 | The springs have opened up. The comparison below the close-up connects their spacing to the two force readings. |
| 27 | 810 | At 60°, the perpendicular component is now 4.9 N. The equation explains the half reading while the same apparatus remains visible. |

For a 1 kg block at rest with the cord parallel to the plane, use 9.81 m/s² for gravity. Calculate both components before rounding. At 30° and 60°, the sine and cosine values swap. A check for “4.9 N” alone would accept a mislabeled force. Pause the new cut and trace each number to its direction.

For a sound example, [play the original flux demo](https://github.com/BlueSoul2003/physics-shorts-director/blob/main/media/electric-flux.mp4) or [rebuild it locally](../examples/flux_demo.py). Each click marks a reading, including the zero at 6.5 s. In the [RC example](scene-recipes.md), each tick represents an extra unit of charge. Those ticks must spread apart. Pick the meaning of a cue before choosing its rhythm.

## Review a revision or a batch

Choose the test that would catch a plausible mistake in this episode.

| Possible editing error | What to test in the next cut |
|---|---|
| A camera move changed the apparent length of a spring. | Hold a second view along the measurement axis. Put a fixed-length segment beside both springs. Compare their endpoints before and after the move. |
| A new voice take changed the meaning of an answer. | If each pass doubles intensity, show the input and three passes as 1×, 2×, 4× and 8×. Say “three doublings” and check the last label against the spoken result. |
| A caption covered the quantity the viewer needed. | Freeze the densest frame on a phone with player controls visible. Locate the unit, arrowhead and exponent without dismissing the controls. Shorten the caption or reframe the shot, then test both languages. |
| A silent render shared the episode number with the approved mix. | Listen for the intended voice and cues. Save the approved file hash after that check. Verify the hash again on the file selected for delivery. |

When a director gives notes, keep the original timecode, what actually happened, what should change and one test for the replacement. For example, “At 13 s, viewers read 4.9 N as the scale reading. Keep the downhill arrow and its label together. Pause again and ask which number the scale reports.” Carry this check to the next shot with competing arrows.

- **Experiment.** Match the last real meter reading before a cut to the first diagram state. Preserve units, polarity and the physical reference point. If the reading is obscured, identify the value as a prediction or choose another shot.
- **Narration.** When a retake replaces a phrase, listen from the previous breath through the next sentence. Verify the spoken number and unit, the displayed calculation and both subtitle tracks at that instant. A shorter retake can move every later cue.
- **Limits and crossings.** Inspect the frame just before, at and after the event. A critical-angle caption must wait for the refracted ray to reach the surface. Check what happens to that ray above the threshold.
- **Batch.** Before a full render, try the longest title, tallest fraction and densest translation in their actual layouts. After a shared change, revisit those frames in each affected export. Check every episode's decisive measurement independently.
- **Handoff.** Record the episode, language, cut, intended audio, file hash and source location in the existing register. Keep the editable captions, stems, credits and scene source with the cut. Match a correction to a timestamp and observable result so it can be tested on the next episode.

## Check the actual file

Run the [checker](../scripts/check_cut.py) from the skill folder with Python 3.10+, FFmpeg with `astats`, and ffprobe on PATH. It reads local files and prints JSON.

```sh
python scripts/check_cut.py examples/incline/incline.en.mp4 --audio absent --size 1080x1920 --seconds 29 --srt examples/incline/incline.zh-Hant.srt --srt examples/incline/incline.en.srt
```

Expect seven cues per file. To check a copied or restored file, add `--sha256` with the digest saved for that exact language and mix. A new encode requires a new review and digest. For a finished cut with sound, replace the filename and dimensions below with the intended delivery values.

```sh
python scripts/check_cut.py final.mp4 --audio required --size 1080x1920 --srt final.srt
```

The checker expects one video stream. It decodes the file and checks for either one non-silent audio stream or no audio stream. Optional dimensions use encoded pixels. The optional duration uses seconds with one frame of tolerance. Each SRT must use UTF-8, numbered single-layer cues and comma-separated milliseconds. Cue times must fit the picture. Different languages can split a sentence differently.

A successful check cannot tell whether the right voice is present, a cue is audible over music, or a label points the right way. Watch and listen before marking the cut ready.
