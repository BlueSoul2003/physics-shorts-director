---
name: physics-shorts-director
description: Design, render or revise a short vertical physics explainer with phenomenon-specific animation, camera, equation layout, captions and synchronized sound. Use for physics Shorts, an explanatory shot, or a series built around observable experiments.
---

# Physics Shorts Director

Start with the viewer’s question. Identify the one change they can point to on screen to answer it. If continuing a series, inspect the closest accepted clip and any specific feedback. Match what helped the viewer follow the experiment. A new topic gets its own staging, camera and sound.

For a complete episode, use the [29-second incline film](examples/incline/incline.en.mp4) and [timed shot guide](references/episode-review.md) to judge continuity, legibility and the final reveal. If video playback is unavailable, extract the six frames in the guide. Treat the film as a reference. Choose a duration that fits the new explanation.

## Choose the skills the shot needs

Keep one episode timeline. When the user supplies a reference, a recording, or real footage, read the relevant section of [Working with other skills](references/companion-workflows.md). For an existing scientific scene, a shader shot or recorded sound effects, the same guide specifies what to pass between tools. Use a companion if it is available and fits that job. Each route also works with ordinary editing tools. A reference study or a voice repair can end at its own requested deliverable.

## Build the explanation

1. Pick the apparatus, what stays fixed, what changes and what can be measured. Calculate two states independently with units. Choose the camera axis that exposes the difference. If a moving camera could fake the result, hold it still during the measurement. Mark slow motion, magnification or time compression where interpretation depends on it.
2. Stage the first measurement, show the intervention, and hold the second measurement long enough to compare. Keep the same object or a fixed scale visible across the cut. Let geometry or a meter establish the change before introducing the equation. Typeset key equations in a box with stacked fractions. Allow room for subscripts, tall fractions and phone controls.
3. Drive geometry, readouts and event times from the same physical state. Choose a renderer available in the project. Shader-based 3D works well for a changing viewpoint, a cutaway or a projection. A chart or composited overlay can make an otherwise invisible quantity measurable. Reuse infrastructure across a series and design the decisive shot afresh for each episode.
4. Give a sound a job. Tie a mechanical cue to visible contact, or let one click stand for a fixed increment of a quantity. Compute its time from the event, then map to the nearest video frame. Check cue spacing, transients and any narration together. When adding music, use original or cleared material and keep credits with the project. If the creator wants to choose, offer the actual candidates. Reuse an accepted choice where appropriate.
5. Fit captions to the requested audience and language. For English and Traditional Chinese editions, time each language by meaning against the same picture and sound. Check Chinese glyphs, line breaks, equation collision and time to read the longest line. Keep editable sidecar subtitles with each captioned export.

## Before handing over a film

- For a revision or batch, follow the [series checks](references/episode-review.md#review-a-revision-or-a-batch). Recheck a correction across every affected language and shot before repeating it across episodes.
- Compare the rendered values against the independent calculation and a limit or symmetry when applicable. Inspect the frame of each key measurement. A correct equation beside the wrong arrow or projection still needs a correction.
- Watch the final file muted at phone size. Can you follow the cause through the cut? Play back with sound and check synchronization, clipping and voice clarity. Check the exported language on screen. Fully decode each requested export. The [cut checker](scripts/check_cut.py) tests a single video, its intended audio state and optional SRT files. See [commands and limits](references/episode-review.md#check-the-actual-file).
- Fix observable failures before handing over. Deliver playable MP4s, editable subtitles and the relevant music or credit links directly. Follow the scope of a shot, a script or a full-film request. Publish a film only when its creator requests publication.
- For a familiar series, deliver the first finished episode directly. If the audience or creative direction has materially changed, a short sample of the decisive shot and its sound makes a cheap first review. Capture feedback as a specific cue, shot or timing change for the next episode.

[Three worked scene designs](references/scene-recipes.md) include numeric checkpoints and failure cases. The [runnable flux example](examples/flux_demo.py) illustrates a fixed-axis measurement with original sound. Its layout and timings belong to that example.
