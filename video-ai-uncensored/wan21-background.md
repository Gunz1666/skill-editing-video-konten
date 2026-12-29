# Wan2.1 — Background, Community, Architecture (detail)

Detail for `wan21/README.md`. Open this for community derivatives,
integration status, evaluation claims, architecture, or citation.
Snapshot of the upstream README as cloned 21 Nov 2026; statuses and
benchmark claims are upstream's, dated 2025, not re-verified here.

## Community works

- [Helios](https://github.com/PKU-YuanGroup/Helios) — minute-scale
  video at 19.5 FPS on one H100 (~10 FPS Ascend NPU), no long-video
  anti-drifting strategy. Page: pku-yuangroup.github.io/Helios-Page/
- [Video-As-Prompt](https://github.com/bytedance/Video-As-Prompt) —
  unified semantic-controlled generation on Wan2.1-14B-I2V,
  Mixture-of-Transformers, in-context concept/style/motion/camera
  control. Page: bytedance.github.io/Video-As-Prompt/
- [LightX2V](https://github.com/ModelTC/LightX2V) — lightweight
  inference framework for Wan2.1/Wan2.2, runs on RTX 5090 and
  RTX 4060 (8 GB VRAM).
- [DriVerse](https://github.com/shalfun/DriVerse) — autonomous-driving
  world model on Wan2.1-14B-I2V, future video from a scene frame and
  trajectory.
- [Training-Free-WAN-Editing](https://github.com/KyujinHan/Awesome-Training-Free-WAN2.1-Editing)
  — training-free editing on Wan2.1-T2V-1.3B (FlowEdit, FlowAlign).
- [Wan-Move](https://github.com/ali-vilab/Wan-Move) — NeurIPS 2025,
  point-level motion control on Wan2.1-I2V-14B.
  Page: wan-move.github.io
- [EchoShot](https://github.com/JoHnneyWang/EchoShot) — multi-shot
  portrait video on Wan2.1-T2V-1.3B, same character across clips.
- [AniCrafter](https://github.com/MyNiuuu/AniCrafter) — human-centric
  animation on Wan2.1-14B-I2V, 3DGS avatars insert/animate a person.
- [HyperMotion](https://vivocameraresearch.github.io/hypermotion/) —
  pose-guided human image animation on Wan2.1.
- [MagicTryOn](https://vivocameraresearch.github.io/magictryon/) —
  video virtual try-on on Wan2.1-14B-I2V.
- [ATI](https://github.com/bytedance/ATI) — trajectory motion control
  (object, local, camera) on Wan2.1-I2V-14B. Page: anytraj.github.io
- [Phantom](https://github.com/Phantom-video/Phantom) — single- and
  multi-subject reference generation on Wan2.1-T2V-1.3B and -14B.
- [UniAnimate-DiT](https://github.com/ali-vilab/UniAnimate-DiT) —
  human image animation on Wan2.1-14B-I2V, inference+training code.
- [CFG-Zero](https://github.com/WeichenFan/CFG-Zero-star) — CFG
  enhancement for Wan2.1 T2V and I2V.
- [TeaCache](https://github.com/ali-vilab/TeaCache) — ~2x acceleration
  for Wan2.1.
- [DiffSynth-Studio](https://github.com/modelscope/DiffSynth-Studio) —
  video-to-video, FP8 quantization, VRAM optimization, LoRA training.

## Integration status (upstream todo snapshot)

- T2V (14B+1.3B): multi-GPU code, checkpoints, Gradio, ComfyUI and
  Diffusers done; Diffusers + multi-GPU not done.
- I2V (14B): same as T2V; Diffusers + multi-GPU not done.
- FLF2V (14B): multi-GPU code, checkpoints, Gradio done; ComfyUI,
  Diffusers, Diffusers + multi-GPU not done.
- VACE (14B+1.3B): multi-GPU code, checkpoints, Gradio, ComfyUI done;
  Diffusers and Diffusers + multi-GPU not done.

## Evaluation (upstream claims, 2025)

Manual evaluation: upstream reports prompt-extended Wan2.1 results
superior to closed- and open-source models for T2V, and Wan2.1 ahead
for I2V. Charts in repo: `assets/t2v_res.jpg`, `assets/i2v_res.png`,
`assets/vben_vs_sota.png`. Internal benchmark: 1,035 prompts, 14 major
dimensions, 26 sub-dimensions, weighted by human-preference weights.

## Architecture

- Diffusion transformer with Flow Matching. T5 encoder for multilingual
  text, cross-attention in each transformer block. MLP (Linear + SiLU)
  processes time embeddings and predicts six modulation parameters,
  shared across blocks with per-block biases. Diagram:
  `assets/video_dit_arch.jpg`.
- Wan-VAE: 3D causal VAE, spatio-temporal compression, lower memory,
  temporal causality. Comparison:
  `assets/video_vae_res.jpg`.
- Data: curated, deduplicated image+video candidate set, four-step
  cleaning on fundamental, visual-quality and motion-quality
  dimensions. Diagram: `assets/data_for_diff_stage.jpg`.

| Model | Dim | In | Out | FFN dim | Freq dim | Heads | Layers |
|---|---|---|---|---|---|---|---|
| 1.3B | 1536 | 16 | 16 | 8960 | 256 | 12 | 30 |
| 14B | 5120 | 16 | 16 | 13824 | 256 | 40 | 40 |

## Citation

```bibtex
@article{wan2025,
  title={Wan: Open and Advanced Large-Scale Video Generative Models},
  author={Team Wan and Ang Wang and Baole Ai and Bin Wen and Chaojie Mao and Chen-Wei Xie and Di Chen and Feiwu Yu and Haiming Zhao and Jianxiao Yang and Jianyuan Zeng and Jiayu Wang and Jingfeng Zhang and Jingren Zhou and Jinkai Wang and Jixuan Chen and Kai Zhu and Kang Zhao and Keyu Yan and Lianghua Huang and Mengyang Feng and Ningyi Zhang and Pandeng Li and Pingyu Wu and Ruihang Chu and Ruili Feng and Shiwei Zhang and Siyang Sun and Tao Fang and Tianxing Wang and Tianyi Gui and Tingyu Weng and Tong Shen and Wei Lin and Wei Wang and Wei Wang and Wenmeng Zhou and Wente Wang and Wenting Shen and Wenyuan Yu and Xianzhong Shi and Xiaoming Huang and Xin Xu and Yan Kou and Yangyu Lv and Yifei Li and Yijing Liu and Yiming Wang and Yingya Zhang and Yitong Huang and Yong Li and You Wu and Yu Liu and Yulin Pan and Yun Zheng and Yuntao Hong and Yupeng Shi and Yutong Feng and Zeyinzi Jiang and Zhen Han and Zhi-Fan Wu and Ziyu Liu},
  journal={arXiv preprint arXiv:2503.20314},
  year={2025}
}
```

## Acknowledgements and contact

Upstream thanks SD3, Qwen, umt5-xxl, diffusers and Hugging Face.
Contact: WeChat group QR image
gw.alicdn.com/imgextra/i2/O1CN01tqjWFi1ByuyehkTSB_!!6000000000015-0-tps-611-1279.jpg;
blog wan.video/welcome.
