# Physics Shorts Director · 物理短片导演

Turn one physics question into a short film where the viewer can see what changes and check the result. This skill helps an AI editor design the experiment, camera, formula, captions and sound for each topic.

![A ring rotates in a uniform electric field. Its projected area falls to half at 60 degrees and to zero at 90 degrees.](media/electric-flux.gif)

The ring keeps its size. Viewed along the field, its opening narrows as it turns. At 60° the same field passes through half the projected area. [Download the MP4 with sound](media/electric-flux.mp4) · [Rebuild the example](skills/physics-shorts-director/examples/flux_demo.py)

## Watch a complete episode

**同一個砝碼，讀數會變小？** Watch the [29-second inclined-plane episode](skills/physics-shorts-director/examples/incline/incline.en.mp4). Pause at 13 seconds. The downward component along the ramp is 4.9 N. At 27 seconds, the scale reads 4.9 N. Can you tell which direction each number describes?

This silent study copy keeps the original English picture and captions. The [shot guide](skills/physics-shorts-director/references/episode-review.md) pairs six frames with the English and Traditional Chinese subtitle files. It also shows how to check a new export for missing sound, subtitle timing errors and the wrong version.

## Try it in Codex

Paste this into Codex, then start a new chat in the same environment.

```text
Use $skill-installer to install physics-shorts-director from
https://github.com/BlueSoul2003/physics-shorts-director/tree/main/skills/physics-shorts-director
```

If the archive download times out, ask the installer to use its Git method (`--method git`).

```text
$physics-shorts-director Make a vertical short for secondary students.
Show why a steeper incline gives a smaller normal force. Deliver an English
and a Traditional Chinese captioned cut. Use a sound cue that helps me read the scale.
```

**中文调用**　`$physics-shorts-director 做一支关于 RC 充电的短片，让学生闭上眼也能听出充电越来越慢。交付繁中、英文字幕两版。`

For a project-local install, copy [the skill folder](skills/physics-shorts-director) to `.agents/skills/physics-shorts-director/` in your project. Other assistants that can read Markdown can follow [SKILL.md](skills/physics-shorts-director/SKILL.md) directly. Rendering needs a video tool in the editor’s environment.

## Bring your own material

| Give the editor | What it can do |
| --- | --- |
| A reference clip or screenshot | Show which framing or reveal suits your topic. You choose what to carry into the edit. |
| An existing simulation or a 3D idea | Check the model and its units, then design a view that lets the viewer see the measurement. |
| Your experiment footage and narration | Connect the observed reading to an animation, repair difficult words and time the subtitles to your voice. |
| A sound library | Place a licensed recording on each physical event and deliver a separate effects track. |

You can combine these in one request. For example: “Here is my recording of an RC circuit and my narration. Keep my voice, animate what happens between two meter readings, and let me hear each extra millicoulomb.” The [companion guide](skills/physics-shorts-director/references/companion-workflows.md) describes how to use specialist skills where available and how to do the same work without them.

## What the editor checks

- Can a viewer answer the opening question by following one visible change? Plan around that moment. A scale, a projected shadow and a set of timed clicks suit different lessons.
- Do the geometry, readout and formula agree? Check units and an independent calculation at two or more states.
- Does the film still explain the change when muted? Then play it with sound and check that each cue lands on the action. Watch the exported caption editions at phone size.

The [three worked examples](skills/physics-shorts-director/references/scene-recipes.md) cover an inclined plane, electric flux and RC charging. The animated example uses original procedural graphics and three measurement cues. You can choose your own soundtrack.

## Rebuild the sample

Install Python 3.10 or later, Pillow 10.1 or later, and FFmpeg with H.264 and AAC support. Run from the repository root:

```sh
python -m pip install "Pillow>=10.1"
python skills/physics-shorts-director/examples/flux_demo.py ./preview
```

Open `preview/electric-flux.mp4` and `preview/electric-flux.gif`. The small English-language example demonstrates a measurement shot. For a full episode, the skill covers the script, requested subtitle languages, music selection and final playback review.

The [MIT license](LICENSE) covers the software. The supplied episode and captions under `examples/incline/` are study references. Obtain the creator's permission before republishing them.
