---
name: solnest-higgsfield-catalog
description: |
  The COMPLETE Higgsfield model inventory (every live model), covering the families the
  official higgsfield-generate skill does not document. Use this whenever a brief needs:
  3D generation (text-to-3D, image-to-3D, multiview-to-3D, GLB, mesh, remesh, retexture,
  rigging, 3D body, Meshy, Tripo, Hunyuan); upscaling or restoration (image upscale,
  video upscale, Topaz, deflicker); background removal (image or video); outpaint or
  canvas expansion; text-to-speech, TTS, voice or audio generation (Inworld, Qwen Audio,
  Seed Audio, Sonilo music); transcription, speech-to-text, clip transcription, or
  image text detection (OCR); or the newer video models (Grok Video, Wan 3.0, MiniMax H3,
  Genjutsu, Ad Multiplier). Also use it to answer "what models do we have",
  "can Higgsfield do X", or to look up any model's exact job_type or parameter schema.
  For prose guidance on mainstream image/video briefs, prefer higgsfield-generate.
---

# Higgsfield: complete model catalog

## Your own changes (read first, every time)

Before anything else, read `~/.solnest/higgsfield-kit/my-instructions.md` if it exists and
follow it. It holds this user's own changes to how this tool works, and it wins over the
defaults in this file.

When the user asks to change how this tool works for them (wording, tone, topics, steps,
defaults, what to include or leave out), write the change into that file in plain words,
create it if needed, and read it back to them. **Never edit this tool's own files for
that.** This tool updates itself automatically and replaces its own files, so a change
made there is lost on the next update. The model list they refreshed themselves
(`references/model-catalog-full.md`, when it is newer than the one the kit ships), their
Higgsfield sign-ins and their credits are never touched by an update either.

## What this is for

The official `higgsfield-generate` skill is the right tool for everyday image and video
briefs. Its bundled `references/model-catalog.md` documents only part of the live lineup (roughly
51 of 84 model display names when measured on 2026-09-20) and **omits entire capability
families**. If you rely on it alone you will
wrongly conclude that Higgsfield cannot do 3D, upscaling, background removal, TTS, or
transcription. It can do all of them.

This skill carries the complete, generated inventory of **every model** Higgsfield offers
(124 when the bundled list was built on 2026-11-25). The first lines of the list say how
many it holds and when it was built.

## Read this first

`references/model-catalog-full.md` is the complete table: every model's display name,
its exact `job_type` (the ID you actually pass to the CLI), its required parameters, and
its key optional parameters. Grouped by type: image, video, 3D, audio, data and text.

## Capability map for the undocumented families

| If the brief asks for | Reach for |
|---|---|
| Text to a 3D model / GLB | `meshy_v6_text_to_3d`, `tripo_3d`, `hunyuan3d_v3_1_text_to_3d` |
| A photo turned into a 3D model | `meshy_v7_image_to_3d`, `tripo_h3_1_image_to_3d`, `image_to_3d` |
| Several photos into one 3D model | `multi_image_to_3d`, `tripo_h3_1_multiview_to_3d` |
| A rigged / animatable 3D character | `image_to_3d` or `meshy_v7_image_to_3d` with `enable_rigging` + `enable_animation`, or `3d_rigging` on an existing `model_url` |
| A 3D human body from a photo | `sam_3_3d_body` |
| Sharpening or enlarging an image | `bytedance_image_upscale`, `topaz_image`, `topaz_image_generative` |
| Sharpening or enlarging a video | `bytedance_video_upscale`, `video_upscale`, `topaz_video` |
| Fixing flicker in a video | `video_deflicker` |
| Cutting out a background | `image_background_remover` (image), `video_background_remover` or `sam_3_video` (video) |
| Extending a canvas beyond its edges | `flux_2_pro_outpaint`, `outpaint` |
| Speech from text | `inworld_text_to_speech`, `qwen_audio_tts`, `text2speech_v2` |
| Sound effects, ambience, music | `seed_audio`, `mirelo_text_to_audio`, `sonilo_music` |
| A transcript from audio or video | `speech2text`, `clip_transcriber` |
| Reading text inside an image (OCR) | `image_text_detection` |

Confirm the exact `job_type` and parameters against
`references/model-catalog-full.md` before running anything. Do not guess an ID.

## Running a job

```bash
higgsfield model get <job_type> --json               # full parameter schema
higgsfield generate cost <job_type> --prompt "..."   # credits, ALWAYS check first
higgsfield generate create <job_type> --prompt "..." # returns a bare job UUID
higgsfield generate wait <job-id>                    # blocks, prints the output URL
```

Four things that trip people up:

1. `generate create` prints **only a job UUID**, no URL. That is success, not failure.
   `generate wait` is what returns the CloudFront asset URL.
2. `higgsfield account` alone prints help. The real call is `higgsfield account status`.
3. **Nothing runs locally.** Every model executes on Higgsfield's servers. No network or
   no credits means no generation, and there is no local fallback.
4. **Most models in this catalog reject `--prompt`.** The habit of writing
   `generate cost <model> --prompt "test"` works for generative models and fails on the
   utility, audio, and data families. Measured 2026-09-20:

   | Call | Result |
   |---|---|
   | `generate cost image_background_remover --prompt "test"` | `Error: Unknown params: prompt` |
   | `generate cost bytedance_image_upscale --prompt "test"` | `Error: Unknown params: prompt` |
   | `generate cost speech2text --prompt "test"` | `Error: Missing required params: audio_references` |
   | `generate cost inworld_text_to_speech --prompt "test"` | `Error: Missing required params: voice` |
   | `generate cost meshy_v6_text_to_3d --prompt "test"` | `Error: Unsupported validation rules` (cost not estimable server-side) |

   Pass the model's **actual required params** from the catalog instead. Media inputs go
   in as upload IDs, not file paths:

   ```bash
   higgsfield upload create ./photo.png          # returns an upload UUID
   higgsfield generate cost image_background_remover --image-references <upload-uuid>
   higgsfield generate create image_background_remover --image-references <upload-uuid>
   ```

   Verified working end to end 2026-09-20: that exact sequence cost 1 credit and returned
   a 1024x1024 **RGBA** PNG from an RGB input, so the cutout is real.

## Cost discipline

Always run `generate cost` before `generate create`. Measured 2026-09-20: `gpt_image_2_5`
is 1 credit, `seedance_2_5` is 35 credits, and the quoted cost matched the actual balance
change exactly, so `generate cost` is trustworthy for budgeting. 3D, upscaling, and video
jobs are not free. Check before firing, and say the cost out loud for anything expensive.

## Keeping this current

The catalog is generated from the live API, never hand-written:

```bash
"$HOME/solnest/higgsfield-kit/bin/py" "$HOME/.claude/skills/solnest-higgsfield-catalog/scripts/build_catalog.py"
```

(The same line works on Mac and in Windows Git Bash. `bin/py` is the Python launcher the
Higgsfield Kit set up. It needs the Higgsfield CLI installed and signed in, and it only
reads model metadata: no credits are spent.)

Re-run it after any Higgsfield release. Never edit the generated output by hand. A list
you refreshed yourself is kept when the kit updates, as long as it is newer than the one
the kit ships.

## Why this lives outside ~/.agents/skills/

`npx skills add higgsfield-ai/skills` **replaces everything under `~/.agents/skills/`
wholesale**. Verified 2026-09-20: a marker line added to the upstream `model-catalog.md`
was silently destroyed by the very next install. Any fix written into the managed skill
directory would revert on the next update with no warning. This skill is unmanaged and
namespaced `solnest-` so the installer cannot collide with it or overwrite it.
