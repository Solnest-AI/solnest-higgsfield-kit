# Higgsfield Model Catalog (COMPLETE, generated)

**124 models** reachable right now (49 image, 47 video, 13 3d, 11 audio, 3 data, 1 text). Generated 2026-11-25 13:58 MST from the live API by `scripts/build_catalog.py`.

This is the COMPLETE inventory. The official `higgsfield-generate` skill's `references/model-catalog.md` documents only the mainstream image and video lineup and omits every 3D, audio, data, and restoration/utility model below. When a brief needs 3D, upscaling, background removal, deflicker, outpaint, text-to-speech, or transcription, use THIS file. For prose guidance on the mainstream image/video models, the upstream catalog is still the better read.

## How to use an entry

```bash
higgsfield model get <job_type> --json          # full param schema
higgsfield generate cost <job_type> --prompt "..."   # credits BEFORE you fire
higgsfield generate create <job_type> --prompt "..."  # returns a bare job UUID
higgsfield generate wait <job-id>              # blocks, prints the output URL
```

`generate create` prints ONLY a job UUID with no URL. That is normal, not a failure. `generate wait` is what returns the CloudFront asset URL. Nothing runs locally: every model executes on Higgsfield's servers, so all of this needs network and credits.

---

## Image models (49)

| Model | `job_type` | Required params | Key optional params |
|---|---|---|---|
| 3D Jutsu Angles | `3d_jutsu_angles` | `prompt` | `aspect_ratio`, `height`, `image_references`, `is_inpaint`, `remove_bg`, `resolution` +1 more |
| AutoSprite Animation | `autosprite` | `image_references` | `folder_id`, `frame_count`, `frame_size`, `is_humanoid`, `kind`, `name` +4 more |
| Bytedance Image Upscale | `bytedance_image_upscale` | none | `image_references`, `remove_bg`, `resolution` |
| FLUX 3 Image | `flux_3_image` | `prompt` | `aspect_ratio`, `batch_size`, `folder_id`, `image_references`, `resolution` |
| FLUX.2 | `flux_2` | `prompt` | `aspect_ratio`, `image_references`, `resolution`, `variant` |
| FLUX.2 Pro Outpaint | `flux_2_pro_outpaint` | none | `expand_bottom`, `expand_left`, `expand_right`, `expand_top`, `folder_id`, `image_references` |
| Flux Kontext | `flux_kontext` | `prompt` | `aspect_ratio`, `image_references` |
| GPT Image 2 | `gpt_image_2` | `prompt` | `aspect_ratio`, `background`, `image_references`, `is_inpaint`, `mask`, `quality` +1 more |
| GPT Image 2.5 | `gpt_image_2_5` | `prompt` | `aspect_ratio`, `background`, `image_references`, `quality`, `resolution`, `variant` |
| GPT Image 2.6 | `gpt_image_2_6` | `prompt` | `aspect_ratio`, `background`, `batch_size`, `frame_count`, `frame_duration_ms`, `image_references` +4 more |
| GPT Image 2.6 Flare | `gpt_image_2_6_flare` | `prompt` | `aspect_ratio`, `background`, `batch_size`, `frame_count`, `frame_duration_ms`, `image_references` +4 more |
| Grok Image | `grok_image` | `prompt` | `aspect_ratio`, `image_references`, `mode`, `resolution` |
| Grok Image 2.0 | `grok_image_2_0` | `prompt` | `aspect_ratio`, `image_references`, `quality`, `resolution` |
| Higgsfield Soul 2.0 | `text2image_soul_v2` | `prompt` | `aspect_ratio`, `custom_reference_id`, `image_references`, `quality`, `seed`, `style_id` |
| Ideogram 4.5 | `ideogram_4_5` | `prompt` | `aspect_ratio`, `batch_size`, `image_references`, `magic_prompt`, `mask`, `quality` +2 more |
| Ideogram 4.6 | `ideogram_4_6` | `prompt` | `aspect_ratio`, `background`, `batch_size`, `image_references`, `magic_prompt`, `mask` +3 more |
| Ideogram 4.6 Precise Edit | `ideogram_4_6_precise_edit` | `image_references`, `prompt` | `batch_size`, `context_window`, `mask`, `quality`, `seed` |
| Ideogram Vector | `ideogram_vector` | `operation` | `aspect_ratio`, `batch_size`, `image_references`, `mode`, `prompt`, `quality` +1 more |
| Image Auto | `image_auto` | `prompt` | `aspect_ratio`, `image_references` |
| Image Background Remover | `image_background_remover` | none | `image_references` |
| Kling Image 4.0 | `kling_image_4_0` | `prompt` | `aspect_ratio`, `image_references`, `kling_element_ids`, `resolution`, `result_type` |
| Kling O1 Image | `kling_omni_image` | `prompt` | `aspect_ratio`, `image_references`, `resolution` |
| MiniMax H3 Image | `minimax_h3_image` | `prompt` | `aspect_ratio`, `batch_size`, `folder_id`, `image_references`, `resolution` |
| Nano Banana | `nano_banana` | `prompt` | `aspect_ratio`, `image_references` |
| Nano Banana 2 | `nano_banana_flash` | `prompt` | `aspect_ratio`, `image_references`, `is_inpaint`, `mask`, `resolution` |
| Nano Banana 2 Lite | `nano_banana_2_lite` | `prompt` | `aspect_ratio`, `image_references`, `is_inpaint`, `mask`, `resolution`, `thinking` |
| Nano Banana 2.1 | `nano_banana_2_1` | `prompt` | `aspect_ratio`, `enable_image_search`, `enable_web_search`, `image_references`, `is_inpaint`, `mask` +4 more |
| Nano Banana Pro | `nano_banana_pro` | `prompt` | `aspect_ratio`, `image_references`, `resolution` |
| Nano Banana Pro | `nano_banana_2_ai_stylist` | `image_references` | `background_preset_id`, `folder_id`, `outfit_preset_ids`, `pose_preset_id`, `user_outfit_ids` |
| Nano Banana Pro | `nano_banana_2_relight` | `brightness`, `color`, `image_references`, `light_quality`, `light_source` | `remove_bg` |
| Nano Banana Pro | `nano_banana_2_skin_enhancer` | `image_references`, `preset_id` | `folder_id`, `remove_bg` |
| Nano Banana Pro | `nano_banana_2_shots` | none | `aspect_ratio`, `image_references` |
| OpenAI Hazel | `openai_hazel` | `prompt` | `aspect_ratio`, `image_references`, `quality` |
| Outpaint | `outpaint` | none | `aspect_ratio`, `folder_id`, `image_references` |
| Property Studio room picture | `realtor_studio_render_still` | `prompt` | `aspect_ratio`, `background`, `batch_size`, `frame_count`, `frame_duration_ms`, `image_references` +4 more |
| Property Studio still | `realtor_studio_still` | `prompt` | `aspect_ratio`, `height`, `image_references`, `is_inpaint`, `remove_bg`, `resolution` +1 more |
| Recraft V4 Styles | `recraft_v4_styles` | `prompt`, `style_id` | `aspect_ratio`, `resolution`, `style_match` |
| Recraft V4.1 | `recraft_v4_1` | `prompt` | `aspect_ratio`, `background_color`, `colors`, `model_type`, `resolution` |
| Seedream 4.5 | `seedream_v4_5` | `prompt` | `aspect_ratio`, `image_references`, `quality` |
| Seedream 5.0 Flash | `seedream_5_0_flash` | `prompt` | `aspect_ratio`, `height`, `image_references`, `resolution`, `width` |
| Seedream 5.0 Lite | `seedream_v5_lite` | `prompt` | `aspect_ratio`, `image_references`, `quality` |
| Seedream 5.0 Pro | `seedream_v5_pro` | `prompt` | `aspect_ratio`, `height`, `image_references`, `is_inpaint`, `remove_bg`, `resolution` +1 more |
| Seedream 5.5 | `seedream_5_5` | `prompt` | `aspect_ratio`, `background`, `image_references`, `resolution` |
| Soul Cast | `soul_cast` | `aspect_ratio` | `budget`, `prompt` |
| Soul Cinematic | `soul_cinematic` | `prompt` | `aspect_ratio`, `custom_reference_id`, `image_references`, `quality` |
| Soul Location | `soul_location` | `prompt` | `aspect_ratio` |
| Topaz | `topaz_image` | `image_references`, `output_height`, `output_width` | `denoise`, `face_enhancement`, `face_enhancement_creativity`, `face_enhancement_strength`, `folder_id`, `sharpen` +1 more |
| Topaz | `topaz_image_generative` | `image_references`, `output_height`, `output_width` | `autoprompt`, `creativity`, `denoise`, `face_enhancement`, `face_enhancement_creativity`, `face_enhancement_strength` +4 more |
| Z Image | `z_image` | `prompt` | `aspect_ratio` |

## Video models (47)

| Model | `job_type` | Required params | Key optional params |
|---|---|---|---|
| Ad Multiplier | `ad_multiplier` | `prompt` | `aspect_ratio`, `audio_references`, `bitrate_mode`, `duration`, `end_image`, `extension_mode` +6 more |
| Ad Multiplier Recreate | `ad_multiplier_v2` | none | `image_references`, `mode`, `prompt`, `resolution`, `section`, `video_references` |
| Bytedance Video Upscale | `bytedance_video_upscale` | `video_references` | `fps`, `model_version`, `preset`, `resolution` |
| Depth Anything Video | `depth_anything_video` | `video_references` | `colormap`, `max_frames`, `resolution`, `side_by_side`, `variant` |
| FLUX 3 Video | `flux_3_video` | `prompt` | `aspect_ratio`, `duration`, `end_image`, `generate_audio`, `image_references`, `resolution` +2 more |
| FLUX 3 Video Edit | `flux_3_video_edit` | `prompt`, `video_references` | `folder_id` |
| FPS Boost | `fps_boost` | `fps`, `variant`, `video_references` | none |
| Gemini Omni Flash | `gemini_omni` | `prompt` | `aspect_ratio`, `duration`, `image_references`, `resolution`, `video_references` |
| Gemini Omni Flash 1.1 | `gemini_omni_flash_1_1` | `mode`, `prompt` | `aspect_ratio`, `duration`, `end_image`, `image_references`, `resolution`, `start_image` +1 more |
| Gemini Omni Flash 1.2 | `gemini_omni_flash_1_2` | `mode`, `prompt` | `aspect_ratio`, `duration`, `end_image`, `image_references`, `resolution`, `start_image` +1 more |
| Genjutsu | `hf_mult_motion_control` | none | `image_references`, `prompt`, `resolution`, `video_references` |
| Genjutsu | `hf_mult_replace_object` | none | `image_references`, `prompt`, `resolution`, `video_references` |
| Genjutsu Lite | `hf_mult_motion_control_flash` | none | `image_references`, `prompt`, `resolution`, `video_references` |
| Genjutsu Lite | `hf_mult_replace_object_flash` | none | `image_references`, `prompt`, `resolution`, `video_references` |
| Google Veo 3.1 | `veo3_1` | `prompt` | `aspect_ratio`, `duration`, `quality`, `start_image`, `variant` |
| Google Veo 3.1 Lite | `veo3_1_lite` | `prompt` | `aspect_ratio`, `duration`, `end_image`, `generate_audio`, `start_image` |
| Grok Imagine Video 1.5 Lite | `grok_video_v15_lite` | `prompt` | `aspect_ratio`, `duration`, `resolution`, `start_image` |
| Grok Video | `grok_video` | `prompt` | `aspect_ratio`, `duration`, `start_image` |
| Grok Video 1.5 | `grok_video_v15` | `prompt` | `audio_references`, `duration`, `image_references`, `resolution`, `start_image` |
| Happy Horse Video | `happy_horse_video` | `prompt` | `aspect_ratio`, `duration`, `resolution`, `start_image` |
| Higgsfield Intone | `intone` | none | `aspect_ratio`, `audio_references`, `bitrate_mode`, `character_images`, `image_references`, `location_image` +2 more |
| Kling 2.6 Video | `kling2_6` | `prompt` | `aspect_ratio`, `duration`, `sound`, `start_image` |
| Kling 3.0 Omni | `kling_o3_image_reference` | `prompt` | `aspect_ratio`, `duration`, `image_references`, `mode`, `multi_prompt`, `multi_shots` +1 more |
| Kling 3.0 Omni (Frames) | `kling_o3_flf` | `prompt` | `aspect_ratio`, `duration`, `end_image`, `mode`, `multi_prompt`, `multi_shots` +2 more |
| Kling 3.0 Omni Edit | `kling_video_edit` | `prompt`, `video_references` | `image_references`, `mode` |
| Kling 3.0 Turbo | `kling3_0_turbo` | `prompt` | `aspect_ratio`, `duration`, `resolution`, `start_image` |
| Kling 4.0 | `kling4_0` | none | `aspect_ratio`, `duration`, `dynamic_range`, `end_image`, `image_references`, `kling_element_ids` +5 more |
| Kling 4.0 Flash | `kling_4_0_flash` | none | `aspect_ratio`, `duration`, `image_references`, `kling_element_ids`, `mode`, `prompt` +3 more |
| Kling v3.0 | `kling3_0` | `prompt` | `aspect_ratio`, `duration`, `end_image`, `mode`, `sound`, `start_image` |
| MAGI-2 | `magi_2` | `prompt` | `aspect_ratio`, `audio_references`, `duration`, `end_image`, `enhance_prompt`, `generate_audio` +5 more |
| MiniMax H3 | `minimax_h3` | none | `aspect_ratio`, `audio_references`, `batch_size`, `duration`, `end_image`, `folder_id` +5 more |
| MiniMax H3 Max | `minimax_h3_max` | `prompt` | `aspect_ratio`, `audio_references`, `batch_size`, `duration`, `end_image`, `folder_id` +4 more |
| Minimax Hailuo | `minimax_hailuo` | `prompt` | `duration`, `end_image`, `resolution`, `start_image`, `variant` |
| Property Studio video | `realtor_studio_video` | `prompt` | `aspect_ratio`, `audio_references`, `bitrate_mode`, `draft`, `draft_job_id`, `duration` +8 more |
| Remove Background | `sam_3_video` | none | `apply_mask`, `frames_count`, `prompt`, `video_references` |
| Seedance 2.0 | `seedance_2_0` | `prompt` | `aspect_ratio`, `audio_references`, `bitrate_mode`, `duration`, `end_image`, `generate_audio` +6 more |
| Seedance 2.0 Mini | `seedance_2_0_mini` | `prompt` | `aspect_ratio`, `audio_references`, `bitrate_mode`, `duration`, `end_image`, `generate_audio` +5 more |
| Seedance 2.5 | `seedance_2_5` | `prompt` | `aspect_ratio`, `audio_references`, `bitrate_mode`, `draft`, `draft_job_id`, `duration` +8 more |
| Topaz | `topaz_video` | `video_references` | `aspect_ratio`, `enhancement`, `frame_interpolation`, `resolution` |
| Topaz Hyperion 2.5 | `topaz_hyperion_2_5` | `video_references` | `output_format` |
| Video Background Remover | `video_background_remover` | none | `video_references` |
| Video Deflicker | `video_deflicker` | `input_video` | `duration`, `folder_id` |
| Video Upscale | `video_upscale` | `input_video` | `duration`, `folder_id` |
| Wan 2.6 Video | `wan2_6` | `prompt` | `aspect_ratio`, `audio_references`, `duration`, `image_references`, `quality`, `video_references` |
| Wan 2.7 | `wan2_7` | `prompt` | `aspect_ratio`, `audio_references`, `duration`, `end_image`, `resolution`, `start_image` |
| Wan 3.0 | `wan3_0` | `prompt` | `aspect_ratio`, `audio_references`, `duration`, `enable_thinking`, `end_image`, `generate_audio` +4 more |
| Wan 3.0 Prime | `wan3_0_prime` | `prompt` | `aspect_ratio`, `audio_references`, `duration`, `enable_thinking`, `end_image`, `generate_audio` +4 more |

## 3D models (13)

> Not covered by the upstream `model-catalog.md`. These are fully reachable via the CLI; the upstream doc simply does not mention them.

| Model | `job_type` | Required params | Key optional params |
|---|---|---|---|
| 3D Body | `sam_3_3d_body` | `image_references` | `export_meshes`, `include_3d_keypoints`, `include_mhr_params` |
| 3D Objects | `sam_3_3d` | `image_references` | `detection_threshold`, `export_textured_glb`, `folder_id`, `prompt`, `seed` |
| 3D Rigging | `3d_rigging` | `model_url` | `animation_action_id`, `enable_animation`, `enable_safety_checker`, `folder_id`, `height_meters` |
| Hunyuan 3D v3.1 Text to 3D | `hunyuan3d_v3_1_text_to_3d` | `prompt` | `enable_pbr`, `face_count`, `generate_type`, `mode` |
| Hunyuan3D v3 Image to 3D | `hunyuan3d_v3_image_to_3d` | `image_references` | `enable_pbr`, `face_count`, `generate_type`, `polygon_type` |
| Image to 3D | `image_to_3d` | `image_references` | `animation_action_id`, `enable_animation`, `enable_pbr`, `enable_rigging`, `enable_safety_checker`, `folder_id` +10 more |
| Meshy 6 Text to 3D | `meshy_v6_text_to_3d` | `prompt` | `animation_action_id`, `enable_animation`, `enable_pbr`, `enable_prompt_expansion`, `enable_rigging`, `enable_safety_checker` +11 more |
| Meshy 7 Image to 3D | `meshy_v7_image_to_3d` | `image_references` | `animation_action_id`, `enable_animation`, `enable_pbr`, `enable_rigging`, `enable_safety_checker`, `folder_id` +11 more |
| Multi-Image to 3D | `multi_image_to_3d` | `image_references` | `animation_action_id`, `enable_animation`, `enable_pbr`, `enable_rigging`, `enable_safety_checker`, `folder_id` +10 more |
| Text to 3D | `tripo_3d` | `prompt` | `auto_size`, `face_limit`, `geometry_quality`, `negative_prompt`, `pbr`, `texture` +1 more |
| Tripo H3.1 Image to 3D | `tripo_h3_1_image_to_3d` | `image_references` | `auto_size`, `face_limit`, `geometry_quality`, `orientation`, `pbr`, `quad` +4 more |
| Tripo H3.1 Multiview to 3D | `tripo_h3_1_multiview_to_3d` | `image_references` | `auto_size`, `face_limit`, `geometry_quality`, `orientation`, `pbr`, `quad` +4 more |
| Tripo P2 Image to 3D | `tripo_p2_image_to_3d` | `image_references` | `auto_size`, `delight`, `export_orientation`, `export_uv`, `face_limit`, `pbr` +6 more |

## Audio models (11)

> Not covered by the upstream `model-catalog.md`. These are fully reachable via the CLI; the upstream doc simply does not mention them.

| Model | `job_type` | Required params | Key optional params |
|---|---|---|---|
| Eleven v4 | `elevenlabs_v4` | `dialogue` | `batch_size`, `similarity_boost`, `stability` |
| Eleven v4 Turbo | `elevenlabs_v4_turbo` | `dialogue` | `batch_size`, `similarity_boost`, `stability` |
| ElevenLabs Music v2 | `elevenlabs_music_v2` | `duration`, `prompt` | `batch_size`, `force_instrumental`, `lyrics` |
| ElevenLabs Music v2.5 | `elevenlabs_music_v2_5` | `duration`, `prompt` | `batch_size`, `force_instrumental`, `lyrics` |
| Inworld Text to Speech | `inworld_text_to_speech` | `prompt`, `voice` | none |
| Mirelo Text to Audio | `mirelo_text_to_audio` | `duration`, `prompt` | none |
| Property Studio voice | `realtor_studio_voice` | `dialogue` | `batch_size`, `similarity_boost`, `stability` |
| Qwen Audio 3.0 TTS Flash | `qwen_audio_tts` | `prompt`, `voice_id`, `voice_type` | `batch_size`, `format`, `instruction`, `language`, `pitch_rate`, `sample_rate` +3 more |
| Seed Audio 1.0 | `seed_audio` | `prompt` | `audio_references`, `format`, `image_references`, `loudness_rate`, `pitch_rate`, `sample_rate` +3 more |
| Sonilo Music | `sonilo_music` | `duration`, `prompt` | none |
| Text to Speech V2 | `text2speech_v2` | `prompt`, `variant`, `voice_id`, `voice_type` | none |

## Data / analysis models (3)

> Not covered by the upstream `model-catalog.md`. These are fully reachable via the CLI; the upstream doc simply does not mention them.

| Model | `job_type` | Required params | Key optional params |
|---|---|---|---|
| Clip Transcriber | `clip_transcriber` | none | `audio_references`, `clips_num` |
| Image Text Detection | `image_text_detection` | `image_references` | none |
| Speech to Text | `speech2text` | `audio_references` | none |

## Text models (1)

| Model | `job_type` | Required params | Key optional params |
|---|---|---|---|
| Brain Activity | `brain_activity` | `medias` | `folder_id` |

---

## Regenerating

```bash
"$HOME/solnest/higgsfield-kit/bin/py" "$HOME/.claude/skills/solnest-higgsfield-catalog/scripts/build_catalog.py"
```

Re-run after any Higgsfield release. This file is generated: edit the script, not the output. It lives OUTSIDE `~/.agents/skills/` on purpose, because `npx skills add higgsfield-ai/skills` replaces everything under there.
