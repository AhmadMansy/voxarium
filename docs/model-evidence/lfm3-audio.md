# LFM3-Audio-2B (Liquid AI)

**Verdict: go, with a conditional licence.**

| | |
| --- | --- |
| Weights | [`LiquidAI/LFM3-Audio-2B`](https://huggingface.co/LiquidAI/LFM3-Audio-2B) @ `58b8831d765fdb2e68e67595b0ff638616c7f8ce`, 21 files, 4.17 GB, not gated |
| Licence | [LFM Open License v1.0](https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/58b8831d765fdb2e68e67595b0ff638616c7f8ce/LICENSE): Apache-2.0-style grant, but section 5 conditions Commercial Use on the user's Legal Entity (including affiliates under common control) staying below the Threshold of USD 10,000,000 annual revenue. Qualified non-profits are exempt for non-commercial use. Recorded as `conditions.revenueCapUsd: 10000000`, so it shows as **conditional** and needs an acknowledgment. |
| Languages | Card: Arabic, Danish, German, Greek, British English, American English, Finnish, French, Hebrew, Italian, Japanese, Korean, Dutch, Polish, Portuguese, Spanish, Swedish, Turkish, Chinese. **Arabic listed** (variety not stated; treated as MSA, medium quality until the listening test). |
| Runtime | `transformers==5.20.2` with `trust_remote_code` (model, processor and Liquid codec code pinned with the weights). The card also lists vLLM and SGLang; the plain Transformers path needs neither. Resolves for Windows (64 packages). |
| First start | Nothing fetched: the codec weights are in `audio_tokenizer/`. |
| Voices | TTS prompt "Perform TTS in <language> using a <female/male> voice": two voices per language. No cloning in the documented TTS path. ASR, voice chat and tool calling are not used. |
| Hardware | 2B; bfloat16 on GPU (target 6 GB VRAM), float32 on CPU (12 GB RAM). |
| Smoke test | **Passed** on Windows 11 x64 (RTX A2000 Laptop, 4 GB), 12 Dec 2026: `scripts/smoke-sidecar.mjs` built the CUDA environment, verified 21 files, then first start and test synthesis: 2.4 s of audio in 8.5 s (peak 0.52, RMS 0.071). The GPU has 4 GB, below the 6 GB target, so the adapter placed the model on the CPU (float32); that explains the slower generation. |
