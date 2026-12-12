# ZONOS3-Mini (Zyphra)

**Verdict: go.**

| | |
| --- | --- |
| Weights | [`Zyphra/ZONOS3-Mini-hf`](https://huggingface.co/Zyphra/ZONOS3-Mini-hf) @ `e39d30df560125d9c434acd5cb0e83e4c2d64e0d` (the Transformers port; the native repo `Zyphra/ZONOS3-Mini` is 31 GB of runtime-specific files), 14 files, 2.39 GB, not gated |
| Licence | Weights Apache-2.0 (model card, `NOTICE`). Remote code MIT (ported from github.com/Zyphra/ZONOS3-Mini) with Apache-2.0 (AntSpeaker, Transformers) and BSD-2-Clause (torchaudio) components; licence texts ship in `licenses/` and are downloaded with the weights. Commercial use allowed. |
| Languages | 43, from the card: en (US, GB), fr, es, de, it, pt-BR, nl, el, sv, da, no, fi, pl, cs, sk, hu, ro, bg, ru, uk, tr, **ar**, he, ka, cmn, ja, ko, vi, id, ms, th, tl, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur. Arabic: listed by the card (MSA); no Arabic release voice and no Arabic text normalization, so it is marked medium quality. |
| Runtime | `transformers==4.57.3` with `trust_remote_code` (code pinned with the weights) and `zyphra-textnorm==0.3.2` (Windows `abi3` wheel). Resolves for Windows (31 packages). |
| First start | Nothing fetched: codec decoder, speaker encoder, tokenizer and 27 voices are in the checkpoint. |
| Voices | 27 release voices in 11 languages (each speaks every language); cloning from a clip through the 192-d speaker embedding. 44.1 kHz output. |
| Hardware | 800M total / ~100M active parameters; LM in bfloat16 on GPU, float32 on CPU. Target: 3 GB VRAM, 8 GB RAM. |
| Smoke test | **Passed** on Windows 11 x64 (RTX A2000 Laptop, 4 GB), 12 Dec 2026: `scripts/smoke-sidecar.mjs` built the CUDA environment, verified 14 files, then first start and test synthesis: 2.13 s of audio in 2.2 s (peak 0.26, RMS 0.033). |
