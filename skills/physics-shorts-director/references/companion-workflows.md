# Working with other skills

Use the episode’s existing edit as the common timeline. Give each specialist only the material it needs and bring its result back to that timeline. Reuse the approved shot, edit or sound when the request touches only one layer.

## A reference clip or a named style

Use `video-style-study` when available. Locate a specific moment in the reference and describe the editing choice a viewer can observe. A screenshot can establish composition. To infer the timing of a reveal, watch the surrounding sequence; to discuss a music cue, listen to the audio. Report what would transfer to this topic and let the creator pick any new traits before saving a name. When they already gave a named, accepted style, read that recipe and proceed.

Pass only the selected direction to the editor, for example “show the meter first, delay the label until the needle settles.” Keep source media use and music selection separate from adopting a technique. If the creator asked only for analysis, deliver the observations and stop there.

## A model, a 3D shot or an existing animation

Use `scientific-visual-director` for a project that has its scientific model toolkit or approved scenes. Recover the model, units, scale and tested checkpoints. State how physical time maps to screen time. Give `shader-art-coding` work only when a shader will reveal the phenomenon. Start with an unlit geometry or depth view, verify the measurement angle, then add light and materials. A tracer, glow or enlarged displacement that helps visibility should remain identifiable as an illustration.

Without those companions, calculate the same checkpoints analytically and render them in the project's available engine. The [electric flux example](../examples/flux_demo.py) uses this path. In a Remotion project let the composition own frame numbers and captions; feed pre-rendered shader pictures or the same model state into that edit. An existing Style Studio recipe can supply typography and pacing. Keep one owner of the camera, one owner of caption timing, and one set of physical values.

## Supplied footage and narration

For an experiment recorded on camera, use `science-field-vlog` if available. Pick a visible anchor such as a pointer, wire or scale marking. Record the source clip and its in/out points. Cut from the visible reading to a diagram, then return to the same reading or object. Label calculated values separately when the camera could not resolve the measurement.

For voice defects or retakes, use `video-dialogue-restoration` if available. Find a clean repeat in the supplied takes before requesting a pickup. Give any pickup request the exact words, source timecode and surrounding phrase. Compare the original and repaired passage at matched loudness over the same music. Keep the voice on a separate track. Once the words and pauses are settled, align the picture and both language captions to that performance. If a term remains unclear, return that timestamp with a playable excerpt for the speaker to correct. When the task is audio-only, retain picture timing.

## Timed sound effects

Derive each measurement cue from the same clock as the animation. Pass the video rate, zero-based frame and time in seconds, the physical event, and what the sound signifies. Keep an event marking a measurement at its measurement frame even when it falls between beats. Use a clean picture and separate voice, music and effects tracks when changing effects; an existing mixed soundtrack may already contain the cue.

Use an approved recording from the creator’s library for a latch, contact or switch. Openverse can help find recordings; check the terms on the source item. A generated Earshot tone may mark a numerical threshold if the creator wants a designed cue. Keep that distinction in the asset notes. When `real-sfx` is available, give it the timed event list and cleared recordings, then request the effects stem and the new mix. In another editor, place the chosen recording at each listed time, aligned to its audible onset. Check against voice and music at the final mix.

### Try the handoff on the flux shot

Run `python examples/flux_demo.py preview --sound-handoff` from the installed skill folder. Open `preview/picture.mp4` and `preview/events.json`. The three markers land at frames 12, 84 and 156 (24 fps), where the angle is 0°, 60° and 90°. Each marks a reading, so even the zero-flux state gets one click. The normal demo MP4 already has the three cues; use the silent picture for the new mix.

If Real SFX is installed with a sound library, run the following **from its directory**, replacing `/path/to/preview` with the absolute path to the demo output. First translate the event list.

```sh
python scripts/from_cues.py /path/to/preview/events.json --video /path/to/preview/picture.mp4 --out /path/to/preview/mix-plan.json --ui library
```

Inspect the three entries under `cues` in the generated plan. Some configurations still resolve a click to a UI pack. To use your chosen recording, set `file` to its absolute path, remove any `uisfx`, `pack`, `id` or `pick` selector from that entry, and retain `t`. Use the same onset-trimmed recording for all three readings. Run the mix and check the resolved file and event times in its report.

```sh
python scripts/mix.py /path/to/preview/mix-plan.json --out /path/to/preview/remix.mp4
```
