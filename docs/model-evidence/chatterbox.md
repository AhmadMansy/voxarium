# Chatterbox Multilingual V3 (Resemble AI): upgrade of the existing entry

**Verdict: go (upgrade from V2).**

| | |
| --- | --- |
| Weights | [`ResembleAI/chatterbox`](https://huggingface.co/ResembleAI/chatterbox) @ `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18` (unchanged revision: it already holds the V3 files). The T3 checkpoint changes from `t3_mtl23ls_v2.safetensors` to `t3_mtl23ls_v3.safetensors`; `ve.pt`, `s3gen.pt`, tokenizer, `conds.pt` and `Cangjie5_TC.json` stay. 3.21 GB. |
| Licence | MIT, unchanged. Perth watermark on every output, unchanged. |
| Languages | 23, unchanged, Arabic included. |
| Runtime | PyPI `chatterbox-tts` is still 0.1.7, which only loads V2. V3 support (`from_local(..., t3_model="v3")`) is on GitHub since `3f35dfc` (May 2026). The recipe keeps `chatterbox-tts==0.1.7` for its pinned dependency stack and adds the source `resemble-ai/chatterbox` @ `ab55923c27757c90cfcc407baa57dc25a7d25217` with `subdir: "src"`, which `start.py` puts ahead of site-packages. Pack version 2 → 3. An environment built from an older recipe version now counts as not installed, and the app offers to rebuild it. Before this change, a version bump did not rebuild anything. |
| What V3 changes | Upstream: better speaker similarity across languages, fewer hallucinated continuations, the alignment analyzer removed, repetition penalty default 1.2. |
| Maintenance | One unconfirmed report says Resemble stopped maintaining Chatterbox in August 2026; the repo had commits in July and November 2026. |
