# Fun-CosyVoice3 0.5B (Alibaba / FunAudioLLM)

**Verdict: go.**

| | |
| --- | --- |
| Weights | [`FunAudioLLM/Fun-CosyVoice3-0.5B-2512`](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) @ `29e01c4e8d000f4bcd70751be16fa94bf3d85a18`. Pinned: 14 files, 5.43 GB. Left out: `llm.rl.pt` (the loader reads `llm.pt`), `speech_tokenizer_v3.batch.onnx` and `flow.decoder.estimator.fp32.onnx` (TensorRT only). Not gated. |
| Licence | Apache-2.0 (model card; GitHub repo licence Apache-2.0). Matcha-TTS submodule: MIT. Commercial use allowed. |
| Languages | Card: zh, en, fr, es, ja, ko, it, ru, de, plus Chinese dialects through instructions. No Arabic. Japanese input should be katakana (upstream note). |
| Runtime | Source `QwenAudio/CosyVoice` (moved from FunAudioLLM) @ `06becc8476ae40d1cb9afe8143e7311e650a301c` and `shivammehta25/Matcha-TTS` @ `dd9105b34bf2be2230f4aa1e4769fb586a3c824e` (the pinned submodule). Requirements trimmed to inference: no deepspeed, TensorRT, gradio, fastapi. `openai-whisper` moved to 20250625 (20231117 no longer builds without `pkg_resources`), `onnxruntime` unpinned from 1.18 so numpy 2 works, and `setuptools` pinned to 80.9.0 because `lightning` 2.2.4 imports `pkg_resources` at run time (setuptools 81+ removed it). `rich`, `gdown`, `matplotlib` and `wget` are imported by the inference path and are kept; `matplotlib` moves from 3.7.5 to 3.11.2, since 3.7 predates numpy 2. Resolves for Windows (90 packages). The source zip contains a few symlinks under `examples/` and `runtime/`; the ZIP extractor writes them as plain files and the inference code does not use them. |
| First start | `wetext` text normalization fetches its FST grammars on first use (inside the model folder). |
| Voices | No built-in speakers in this checkpoint: zero-shot cloning (with transcript), cross-lingual cloning (without), instruct2 for emotion, speed, volume and dialect. |
| Hardware | Target: 4 GB VRAM, 12 GB RAM. CosyVoice picks CUDA whenever it is available, so the adapter hides a GPU that is too small. |
| Training-only import | The model config names `cosyvoice.dataset.processor`, which imports `pyworld` (no wheels outside Windows) for `compute_f0`, a training step. It is not installed: the adapter registers a stand-in module that raises if ever called. |
| Smoke test | **Passed** on Windows 11 x64 (RTX A2000 Laptop, 4 GB), 12 Dec 2026: environment built from recipe version 3, 14 files verified, then first start and test synthesis without `pyworld`: 1.92 s of audio in 23.1 s on the CPU (the 4 GB GPU is below the 4 GB + headroom target), peak 0.56, RMS 0.062. Earlier attempts found the empty-ZIP-entry extractor bug, the `setuptools` 81+ `pkg_resources` removal and four trimmed dependencies; each is fixed. |
