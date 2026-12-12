# Pocket TTS (Kyutai)

**Verdict: go, with a conditional licence; gated.**

| | |
| --- | --- |
| Weights | [`kyutai/pocket-tts`](https://huggingface.co/kyutai/pocket-tts) @ `64d365c78d353ddeadadf12dd2a2baaeeb7ae602`. Pinned: the six base language folders (english, french, german, portuguese, italian, spanish), each with `model.safetensors`, tokenizer and catalog voice embeddings: 180 files, 2.31 GB. The 24-layer and experimental English checkpoints are left out. **Gated** (automatic approval): the user accepts the terms on Hugging Face and adds a read token, like Phonon 40M and OpenAudio. |
| Licence | Weights CC-BY-4.0 (model card); package `pocket-tts` MIT. Commercial use allowed **with attribution**: recorded as `conditions.attribution`, so History offers the credit on every take. The gate's prohibited-use terms forbid cloning a voice without explicit, lawful consent and impersonation. Catalog voices come from recordings with their own licences ([kyutai/tts-voices](https://huggingface.co/kyutai/tts-voices)). The ungated `kyutai/pocket-tts-without-voice-cloning` (also CC-BY-4.0) was considered and not used, because it cannot clone. |
| Languages | Card: en, fr, de, pt, it, es. No Arabic. |
| Runtime | `pocket-tts==4.0.1` (pure Python) on CPU PyTorch (`torch.cuda: null`). Resolves for Windows (54 packages). Its YAML configs point at the Hub, so the adapter writes local copies pointing at the verified files: nothing is fetched at run time. |
| Hardware | CPU only, 2 GB RAM. |
| Smoke test | Not run: `scripts/smoke-sidecar.mjs` refuses gated models (no token in a headless run). Needs a manual install with a token. |
