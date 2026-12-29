# Wan2.1 — Command Variants (detail)

Detail for `wan21/README.md`. Open this when you need multi-GPU,
prompt-extension, Diffusers, Gradio, FLF2V or VACE command variants.
Single-GPU basics stay in the README. All commands run from the
`wan21/` repo root unless noted. Checkpoint download and model table:
see README.

## Multi-GPU (FSDP + xDiT USP)

```sh
pip install "xfuser>=0.4.1"
torchrun --nproc_per_node=8 generate.py --task t2v-14B --size 1280*720 \
  --ckpt_dir ./Wan2.1-T2V-14B --dit_fsdp --t5_fsdp --ulysses_size 8 \
  --prompt "Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage."
```

Same pattern for the other tasks: add `--dit_fsdp --t5_fsdp
--ulysses_size 8` (and `--task`/`--ckpt_dir`/`--image`/
`--first_frame`/`--last_frame`/`--src_ref_images` as in README).

- Ulysses (`--ulysses_size $GPU_NUMS`): `num_heads` must be divisible
  by `ulysses_size`. The 1.3B model has `num_heads` 12, not divisible
  by 8, so on 8 GPUs use Ring instead.
- Ring (`--ring_size $GPU_NUMS`): sequence length must be divisible by
  `ring_size`.
- Ulysses and Ring can be combined.
- T2I multi-GPU adds `--base_seed 0 --frame_num 1`.

## Prompt extension

Enable with `--use_prompt_extend`; `--prompt_extend_target_lang 'zh'`
in the examples. Change the extension model with
`--prompt_extend_model` (local path or Hugging Face model ID).

### DashScope API (`--prompt_extend_method 'dashscope'`)

- Needs a `dashscope.api_key`; set env `DASH_API_KEY`. International
  Alibaba Cloud site also needs
  `DASH_API_URL='https://dashscope-intl.aliyuncs.com/api/v1'`.
- Extension models: `qwen-plus` for text-to-video, `qwen-vl-max` for
  image-to-video.
- API key setup docs: alibabacloud.com/help/en/model-studio (EN) or
  help.aliyun.com/zh/model-studio (CN), "first-api-call-to-qwen".

```sh
DASH_API_KEY=your_key python generate.py --task t2v-14B --size 1280*720 \
  --ckpt_dir ./Wan2.1-T2V-14B --prompt "<prompt>" \
  --use_prompt_extend --prompt_extend_method 'dashscope' \
  --prompt_extend_target_lang 'zh'
```

I2V/FLF2V: same flags on their README commands (`--task i2v-14B` /
`flf2v-14B` with `--image` or `--first_frame`/`--last_frame`).

### Local Qwen (`--prompt_extend_method 'local_qwen'`)

- T2V: `Qwen/Qwen2.5-14B-Instruct`, `Qwen/Qwen2.5-7B-Instruct` or
  `Qwen/Qwen2.5-3B-Instruct`.
- I2V / FLF2V: `Qwen/Qwen2.5-VL-7B-Instruct` or
  `Qwen/Qwen2.5-VL-3B-Instruct`.
- Larger extension model = better extension, more GPU memory.

```sh
python generate.py --task i2v-14B --size 1280*720 \
  --ckpt_dir ./Wan2.1-I2V-14B-720P --image examples/i2v_input.JPG \
  --use_prompt_extend --prompt_extend_model Qwen/Qwen2.5-VL-7B-Instruct \
  --prompt "<prompt>"
```

T2I with extension: add `--use_prompt_extend` to the README t2i command
(single- or multi-GPU).

## Diffusers

Models: `Wan-AI/Wan2.1-T2V-14B-Diffusers`,
`Wan-AI/Wan2.1-T2V-1.3B-Diffusers`,
`Wan-AI/Wan2.1-I2V-14B-480P-Diffusers`,
`Wan-AI/Wan2.1-I2V-14B-720P-Diffusers`.
Pipeline docs: huggingface.co/docs/diffusers/main/en/api/pipelines/wan
(T2V `WanPipeline`, I2V `WanImageToVideoPipeline`). Upstream note in
source: these examples do not integrate prompt extension or
distributed inference.

### Text-to-Video

```python
import torch
from diffusers.utils import export_to_video
from diffusers import AutoencoderKLWan, WanPipeline
from diffusers.schedulers.scheduling_unipc_multistep import UniPCMultistepScheduler

model_id = "Wan-AI/Wan2.1-T2V-14B-Diffusers"
vae = AutoencoderKLWan.from_pretrained(model_id, subfolder="vae", torch_dtype=torch.float32)
flow_shift = 5.0  # 5.0 for 720P, 3.0 for 480P
scheduler = UniPCMultistepScheduler(prediction_type='flow_prediction',
    use_flow_sigmas=True, num_train_timesteps=1000, flow_shift=flow_shift)
pipe = WanPipeline.from_pretrained(model_id, vae=vae, torch_dtype=torch.bfloat16)
pipe.scheduler = scheduler
pipe.to("cuda")

prompt = "A cat and a dog baking a cake together in a kitchen. The cat is carefully measuring flour, while the dog is stirring the batter with a wooden spoon. The kitchen is cozy, with sunlight streaming through the window."
negative_prompt = "Bright tones, overexposed, static, blurred details, subtitles, style, works, paintings, images, static, overall gray, worst quality, low quality, JPEG compression residue, ugly, incomplete, extra fingers, poorly drawn hands, poorly drawn faces, deformed, disfigured, misshapen limbs, fused fingers, still picture, messy background, three legs, many people in the background, walking backwards"

output = pipe(prompt=prompt, negative_prompt=negative_prompt,
              height=720, width=1280, num_frames=81,
              guidance_scale=5.0).frames[0]
export_to_video(output, "output.mp4", fps=16)
```

### Image-to-Video

```python
import torch
import numpy as np
from diffusers import AutoencoderKLWan, WanImageToVideoPipeline
from diffusers.utils import export_to_video, load_image
from transformers import CLIPVisionModel

model_id = "Wan-AI/Wan2.1-I2V-14B-720P-Diffusers"
image_encoder = CLIPVisionModel.from_pretrained(
    model_id, subfolder="image_encoder", torch_dtype=torch.float32)
vae = AutoencoderKLWan.from_pretrained(
    model_id, subfolder="vae", torch_dtype=torch.float32)
pipe = WanImageToVideoPipeline.from_pretrained(
    model_id, vae=vae, image_encoder=image_encoder,
    torch_dtype=torch.bfloat16)
pipe.to("cuda")

image = load_image("https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/diffusers/astronaut.jpg")
max_area = 720 * 1280
aspect_ratio = image.height / image.width
mod_value = pipe.vae_scale_factor_spatial * pipe.transformer.config.patch_size[1]
height = round(np.sqrt(max_area * aspect_ratio)) // mod_value * mod_value
width = round(np.sqrt(max_area / aspect_ratio)) // mod_value * mod_value
image = image.resize((width, height))
prompt = ("An astronaut hatching from an egg, on the surface of the moon, "
          "the darkness and depth of space realised in the background. "
          "High quality, ultrarealistic detail and breath-taking "
          "movie-like camera shot.")
negative_prompt = "Bright tones, overexposed, static, blurred details, subtitles, style, works, paintings, images, static, overall gray, worst quality, low quality, JPEG compression residue, ugly, incomplete, extra fingers, poorly drawn hands, poorly drawn faces, deformed, disfigured, misshapen limbs, fused fingers, still picture, messy background, three legs, many people in the background, walking backwards"

output = pipe(image=image, prompt=prompt,
              negative_prompt=negative_prompt,
              height=height, width=width, num_frames=81,
              guidance_scale=5.0).frames[0]
export_to_video(output, "output.mp4", fps=16)
```

## Gradio (local UI, in `gradio/`)

Checkpoint paths below are as upstream wrote them; point them at where
you actually downloaded the weights.

```sh
cd gradio
# T2V 14B, DashScope extension
DASH_API_KEY=your_key python t2v_14B_singleGPU.py \
  --prompt_extend_method 'dashscope' --ckpt_dir ./Wan2.1-T2V-14B
# T2V 14B, local extension
python t2v_14B_singleGPU.py --prompt_extend_method 'local_qwen' \
  --ckpt_dir ./Wan2.1-T2V-14B

# I2V: 480P only, 720P only, or both
DASH_API_KEY=your_key python i2v_14B_singleGPU.py \
  --prompt_extend_method 'dashscope' --ckpt_dir_480p ./Wan2.1-I2V-14B-480P
DASH_API_KEY=your_key python i2v_14B_singleGPU.py \
  --prompt_extend_method 'dashscope' --ckpt_dir_720p ./Wan2.1-I2V-14B-720P
DASH_API_KEY=your_key python i2v_14B_singleGPU.py \
  --prompt_extend_method 'dashscope' \
  --ckpt_dir_480p ./Wan2.1-I2V-14B-480P \
  --ckpt_dir_720p ./Wan2.1-I2V-14B-720P

# FLF2V 720P
DASH_API_KEY=your_key python flf2v_14B_singleGPU.py \
  --prompt_extend_method 'dashscope' --ckpt_dir_720p ./Wan2.1-FLF2V-14B-720P
```

VACE Gradio (from repo root):

```sh
python gradio/vace.py --ckpt_dir ./Wan2.1-VACE-1.3B
python gradio/vace.py --mp --ulysses_size 8 --ckpt_dir ./Wan2.1-VACE-14B/
```

## VACE preprocessing

Inputs: text prompt plus optional video, mask and reference images.
Preprocessed inputs are `src_video`, `src_mask`, `src_ref_images`,
`prompt`. Reference-to-Video (R2V) can skip preprocessing;
Video-to-Video (V2V) and Masked V2V (MV2V) need it (depth, pose or
masked regions). Code: github.com/ali-vilab/VACE
(`vace/vace_preproccess.py`); full instructions in its `UserGuide.md`.

Input can be any resolution, but output size should stay in the
480P/720P range given in the README for best results.
