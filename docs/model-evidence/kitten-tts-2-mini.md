# Kitten TTS 2 Mini (KittenML)

**Verdict: go.**

| | |
| --- | --- |
| Weights | [`KittenML/kitten-tts-2-mini`](https://huggingface.co/KittenML/kitten-tts-2-mini) @ `8e89ae2a718ee4bb893c67d67657e520e6112faf`. Pinned: config, vocab, the int8 ONNX graph (82.7 MB), 15 voice packs and the English G2P (`g2p/`): 23 files, 0.15 GB. The float32 safetensors and int4 graph are not downloaded. Not gated. |
| Licence | Apache-2.0 for "the models, voice packs and the bundled G2P files" (model card). Note: the larger **Kitten TTS 2** (1.7B) is under the Stellon Labs Community License with a USD 1M cap; it is **not** the model added here. |
| Languages | 16 (card): en, de, es, it, pt, ru, hi, da, fi, fr, ja, ko, nl, sv, sw, tr. No Arabic. English voices also speak de, es, it, pt, ru. |
| Runtime | `kittenml==0.9.9`. Its dependencies include PyTorch (used by the English BART G2P fallback), so the recipe uses the CPU build (`torch.cuda: null`). Resolves for Windows (115 packages). |
| First start | Nothing fetched: `KittenTTS(<local dir>)` reads `config.json` and the G2P files locally. |
| Hardware | CPU only, 2 GB RAM. |
| Smoke test | **Passed** on Windows 11 x64 (RTX A2000 4 GB laptop, CPU path), 12 Dec 2026: `scripts/smoke-sidecar.mjs` built the environment, verified 23 files, first start and test synthesis 2.3 s of audio in 0.73 s (peak 0.75, RMS 0.13). The environment build took 7 h on a ~1 MB/s connection; that is download time, not a build problem. |
