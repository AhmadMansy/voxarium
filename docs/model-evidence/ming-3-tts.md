# Ming-3.0-tts 0.5B (Ant Group / inclusionAI)

**Verdict: go.**

| | |
| --- | --- |
| Weights | [`inclusionAI/Ming-3.0-tts-0.5B`](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B) @ `ffd36ab5764c39c7e5565dfed66a3aeeced58ab9`, 11 files, 3.00 GB, not gated |
| Licence | MIT ([LICENSE](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B/blob/ffd36ab5764c39c7e5565dfed66a3aeeced58ab9/LICENSE), "Copyright (c) 2025 inclusionAI"). Code: MIT ([GitHub](https://github.com/inclusionAI/Ming-3.0-tts)). One news article mentioned OpenMDW-1.1; the licence file and model card both say MIT. Commercial use allowed; no revenue cap, hosting or attribution terms beyond the MIT notice. |
| Languages | Model card: zh, en, de, es, fr, ko, ja. **No Arabic.** ja/ko/de/fr/es need an explicit language ID. |
| Runtime | No PyPI package: inference code from GitHub source `inclusionAI/Ming-3.0-tts` @ `c88c023ea6ccc08fd1e7a1d289cb6246c21deff1` (zip SHA-256 `1f91400c…dcb6b8`). `requirements.txt`: torch 2.6.0, transformers 4.46.3, diffusers 0.33.0, x_transformers 2.9.2, onnxruntime. Resolves for `x86_64-pc-windows-msvc` with the pinned uv 0.13.6 (50 packages). `flash-attn` optional (SDPA fallback). |
| Windows notes | Text normalization needs `pynini` (no Windows wheel): the adapter passes `text_normalization=False`, so numbers are read as written. |
| First start | No auxiliary downloads: the speaker encoder (`campplus.onnx`) and tokenizer ship in the weights repo. |
| Voices | Built-in English voices `US_Emma`, `UK_George`, `UK_Charlotte` (IP task); zero-shot cloning from a clip; FREEFORM natural-language direction; inline paralinguistic tags (`[Laughter]`, `[Sigh]`, …). |
| Hardware | bfloat16 weights, 0.5B. Target: 3 GB VRAM, 8 GB RAM; falls back to the CPU below 3 GB VRAM. |
| Leaderboards (context only) | Artificial Analysis, October 2026: #1 open-weights model on Controlled Voice and Pronunciation Robustness; open-weights Provider Voice Elo 1175. |
| Smoke test | **Passed** on Windows 11 x64 (RTX A2000 Laptop, 4 GB), 12 Dec 2026: `scripts/smoke-sidecar.mjs` built the CUDA environment, verified 11 files, then first start and test synthesis: 2.2 s of audio in 4.4 s (peak 0.43, RMS 0.065). The first attempt failed while extracting the source archive (empty files in the ZIP); fixed in the extractor. |
