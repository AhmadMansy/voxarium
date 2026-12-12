# Fun-CosyVoice3 0.5B (Alibaba / FunAudioLLM)

**Verdict: go.**

| | |
| --- | --- |
| Weights | [`FunAudioLLM/Fun-CosyVoice3-0.5B-2512`](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) @ `29e01c4e8d000f4bcd70751be16fa94bf3d85a18`. Pinned: 14 files, 5.43 GB. Left out: `llm.rl.pt` (the loader reads `llm.pt`), `speech_tokenizer_v3.batch.onnx` and `flow.decoder.estimator.fp32.onnx` (TensorRT only). Not gated. |
| Licence | Apache-2.0 (model card; GitHub repo licence Apache-2.0). Matcha-TTS submodule: MIT. Commercial use allowed. |
| Languages | Card: zh, en, fr, es, ja, ko, it, ru, de, plus Chinese dialects through instructions. No Arabic. Japanese input should be katakana (upstream note). |
| Runtime | Source `QwenAudio/CosyVoice` (moved from FunAudioLLM) @ `06becc8476ae40d1cb9afe8143e7311e650a301c` and `shivammehta25/Matcha-TTS` @ `dd9105b34bf2be2230f4aa1e4769fb586a3c824e` (the pinned submodule). Requirements trimmed to inference: no deepspeed, TensorRT, gradio, fastapi. `openai-whisper` moved to 20250625 (20231117 no longer builds without `pkg_resources`) and `onnxruntime` unpinned from 1.18 so numpy 2 works. Resolves for Windows (90 packages). The source zip contains a few symlinks under `examples/` and `runtime/`; the ZIP extractor writes them as plain files and the inference code does not use them. |
| First start | `wetext` text normalization fetches its FST grammars on first use (inside the model folder). |
| Voices | No built-in speakers in this checkpoint: zero-shot cloning (with transcript), cross-lingual cloning (without), instruct2 for emotion, speed, volume and dialect. |
| Hardware | Target: 4 GB VRAM, 12 GB RAM. CosyVoice picks CUDA whenever it is available, so the adapter hides a GPU that is too small. |
