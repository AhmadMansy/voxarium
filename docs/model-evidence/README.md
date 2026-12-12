# Model evidence

Milestone 3, Phase 0: no model enters `scripts/build-manifests.mjs` until it has a file here recording its licence,
languages, weights, runtime, first start and hardware, checked against the model card, licence file and repository
at a pinned revision. Each file ends with a verdict: **go**, **go (Linux only)**, **defer** or **drop**.

Checked on 12 December 2026.

| Model | Verdict | Licence | Arabic | Smoke test (Windows) |
| --- | --- | --- | --- | --- |
| [Ming-3.0-tts 0.5B](ming-3-tts.md) | go | MIT | no | **passed** |
| [ZONOS3-Mini](zonos3-mini.md) | go | Apache-2.0 | yes | **passed** |
| [Kitten TTS 2 Mini](kitten-tts-2-mini.md) | go | Apache-2.0 | no | **passed** |
| [Fun-CosyVoice3 0.5B](cosyvoice3.md) | go | Apache-2.0 | no | **passed** |
| [LFM3-Audio-2B](lfm3-audio.md) | go (conditional licence) | LFM Open v1.0, revenue cap USD 10M | yes | **passed** |
| [Pocket TTS](pocket-tts.md) | go (conditional licence, gated) | CC-BY-4.0, attribution | no | not run: gated |
| [Chatterbox Multilingual V3](chatterbox.md) | go (upgrade) | MIT | yes | **passed** |
| [Step-Audio-EditX](step-audio-editx.md) | **drop** | none on the weights | unconfirmed | — |

Not legal advice. Licence terms are summarised from the licence files linked in each entry.
