# Voxarium — Milestone 3 plan: flagship Arabic and English models

**Status:** Proposal · **Date:** 8 December 2026 · **Depends on:** Milestone 1 (sidecar runtime, install pipeline, licence gates)

> Not legal advice. Items marked **(verify)** come from secondary sources (blogs, mirrors, leaderboard
> write-ups) or general knowledge, and must be confirmed against the official model card, licence file and
> repository before the entry ships.

---

## Status (12 December 2026)

- Phase 1 merged (PR #20).
- **Added outside the original candidate list**, each with a Phase 0 file in
  [`docs/model-evidence/`](model-evidence/README.md): Ming-3.0-tts 0.5B, ZONOS3-Mini, Kitten TTS 2 Mini and
  Fun-CosyVoice3 0.5B (permissive), LFM3-Audio-2B (revenue cap, conditional) and Pocket TTS (attribution,
  gated). Chatterbox moved to Multilingual V3. Every new pack starts at tier **C**.
- **Step-Audio-EditX: drop** for now. Its weights carry no licence (only the code is Apache-2.0), so the
  `edit` capability has no shipping model yet.
- Pocket TTS covers Wave A's Pocket TTS row. Dia, Orpheus and Waves B–D are unchanged.

## 1. Why this milestone

Voxarium ships 17 models. Its best commercial models are VoxCPM2 and MOSS-TTS, and its best overall model is
Breeze TTS 2 (non-commercial). Since then, several open-weights models have reached or passed ElevenLabs v3 on
public blind tests (Artificial Analysis Speech Arena, TTS Arena V2). Most of them are non-commercial, and a few
are permissive.

The goal is for Voxarium to offer **the best local voice available for each use**:

- **Best quality you can ship commercially**, in English and in Arabic.
- **Best quality overall**, for personal, research and non-commercial work, behind the existing licence gate.

A user should see in the Models page which models are which, without reading licence files themselves.

## 2. Goals and non-goals

**Goals**

1. Add **11 models** (section 3), each one downloadable, verified, and spoken through the real supervisor on
   Windows before it ships.
2. Extend the licence model so **conditional** licences (revenue caps, no-hosting clauses, attribution, Llama
   terms) are shown and gated honestly, not squeezed into `commercial: true/false`.
3. Add an **"edit" capability** (Step-Audio-EditX) and use the existing dialogue support for multi-speaker models
   (Dia, VibeVoice).
4. Run a **fixed Arabic and English listening test** across new and existing models, and set each model's
   `rating` from that evidence instead of from leaderboard claims.

**Non-goals**

- Cloud or API engines (ElevenLabs, Cartesia, Mistral API). Voxarium stays local-only.
- Making non-commercial models commercial. We show the terms; we never grant rights.
- In-app (Python-free) versions of these models. All of them are PyTorch or native-binary sidecars.
- Fine-tuning or training Arabic voices.

## 3. The models

### 3.1 Candidates

| # | Model | Repo **(verify)** | Arabic | English | Licence **(verify)** | Commercial | VRAM target **(verify)** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **Step-Audio-EditX** (StepFun) | `stepfun-ai/Step-Audio-EditX` | unconfirmed | ✅ | Apache-2.0 (mirrors) | ✅ if confirmed | 12–16 GB |
| 2 | **Dia** (Nari Labs) | `nari-labs/Dia-1.6B` (or newer Dia release) | ❌ | ✅ dialogue | Apache-2.0 | ✅ | ~10 GB |
| 3 | **Orpheus 3B** (Canopy Labs) | `canopylabs/orpheus-3b-0.1-ft` | ❌ | ✅ | Apache-2.0 + Llama 3.2 Community | ✅ conditional | 8–12 GB |
| 4 | **Kyutai Pocket TTS** | `kyutai/pocket-tts` | ❌ | ✅ | CC-BY-4.0 (attribution); 40M checkpoints CC-BY-NC | ✅ conditional | CPU |
| 5 | **Higgs Audio v3 TTS 4B** (Boson AI) | `bosonai/higgs-audio-v3-tts-4b` (renamed `higgs-tts-3-4b`?) | likely (100 langs) | ✅ | Boson research and non-commercial, plus a creator grant | ❌ (creator grant: conditional) | ~16 GB |
| 6 | **Voxtral 4B TTS** (Mistral) | `mistralai/Voxtral-4B-TTS-2603` | ✅ | ✅ | CC-BY-NC-4.0, preset voices only | ❌ | ~16 GB |
| 7 | **Fish Audio S2 Pro** | `fishaudio/s2-pro` | unconfirmed (80+ langs) | ✅ | Fish Audio Research License | ❌ | 16–24 GB |
| 8 | **Fish Audio Drama 3** | `fishaudio/drama-3`; GGUF `Jmica/Drama-3-GGUF` | multilingual, unconfirmed | ✅ | Fish Audio Community License v1.0 | ⚠️ under USD 500k revenue, no hosted service | 24 GB (Q3_K_S, 18.93 GB file) |
| 9 | **VoiceTut-TTS** (Egyptian Arabic) | `mohammedaly22/VoiceTut-TTS` | ✅ Egyptian + code-switching | ✅ | Labelled Apache-2.0, but fine-tuned from OmniVoice (CC-BY-NC) | ❌ until cleared | as OmniVoice |
| 10 | **Microsoft VibeVoice** | `microsoft/VibeVoice-*` | ❌ | ✅ long-form, multi-speaker | MIT code; model card says research only | ❌ | 8–16 GB |
| 11 | **NVIDIA Magpie-Multilingual** | NVIDIA NGC / HF **(verify)** | unconfirmed | ✅ | unknown | unknown | unknown |

### 3.2 Where each one fits

| Use | Today | After this milestone |
| --- | --- | --- |
| Commercial, Arabic | VoxCPM2, MOSS-TTS, SILMA, Chatterbox, Supertonic | unchanged, unless Step-Audio-EditX turns out to speak Arabic |
| Commercial, English | Kokoro, Qwen3-TTS, VoxCPM2, Chatterbox, Sopro, Audio8 | **+ Step-Audio-EditX, Orpheus, Dia, Pocket TTS** |
| Best overall, Arabic | OmniVoice, OpenAudio S1-mini | **+ Voxtral, Higgs v3, Drama 3, S2 Pro, VoiceTut (Egyptian)** |
| Best overall, English | Breeze TTS 2, OpenAudio S1-mini | **+ Drama 3, S2 Pro, Higgs v3, Voxtral, VibeVoice** |

Chatterbox is reported unmaintained since August 2026 **(verify)**. It stays in the registry, but no new feature
should depend on it.

## 4. Phase 0 — verification gate (before any code)

No model enters `build-manifests.mjs` until it has a filled row in `docs/model-evidence/<id>.md` covering:

1. **Licence:** link to the licence file at a pinned revision; commercial use, output rights, hosting, attribution,
   revenue caps, use restrictions, and the licence of every component (codec, tokenizer, base LLM, phonemizer).
2. **Languages:** the model card's own list. Arabic counts only if the card lists it; "multilingual" is not
   enough. Note which Arabic varieties (MSA, Egyptian, Gulf).
3. **Weights:** repo, revision hash, file list and total size; whether the repo is gated (needs an HF token).
4. **Runtime:** inference package and version, Python version, PyTorch version, and whether it runs on **Windows
   x64 without a compiler, vLLM, SGLang or Triton**. If the only documented path is vLLM or SGLang (Voxtral,
   Higgs v3, Orpheus), find or write a plain `transformers` path, or mark the model Linux-only.
5. **First start:** auxiliary downloads (codecs such as SNAC, DAC, XCodec; G2P dictionaries) to be pinned in
   `pins` or fetched during `--prepare`.
6. **Hardware:** measured peak VRAM and RAM for one 20-second sentence at the default quality, on the reference
   machine (RTX 3060 12 GB) and, where it applies, a 24 GB card.

**Exit:** each candidate is marked *go*, *go (Linux only)*, *defer* or *drop*. Magpie and VibeVoice are expected to
be the most likely *defer* (unknown licence; repository availability).

## 5. Phase 1 — registry and licence model

Changes in `src/models/types.ts`, `scripts/build-manifests.mjs` and the Models page:

1. **Licence shape.** Add optional fields next to `commercial` and `restricted`:

   ```ts
   license: {
     id, name, url, commercial, restricted,
     conditions?: {
       revenueCapUsd?: number      // Drama 3: 500000
       noHostedService?: boolean   // Drama 3, Higgs v3
       attribution?: string        // "Built with Fish Audio", "Boson AI's Higgs Audio", CC-BY credit
       baseModelLicense?: string   // Orpheus: "Llama 3.2 Community License"
       outputsRestricted?: boolean
       inheritedFrom?: string      // VoiceTut: "k2-fsa/OmniVoice (CC-BY-NC-4.0)"
     }
   }
   ```

   `commercial` stays a plain boolean for filtering. A model with any `conditions` gets a **Conditional** badge,
   requires the same per-licence-ID acknowledgment as restricted models, and its card lists each condition in
   plain words.

2. **Attribution in History and export.** When a take comes from a model with `conditions.attribution`, the
   History row and the export dialog show the credit text so it can be copied.

3. **Capability `edit`.** `caps({ edit: true })` for Step-Audio-EditX: the Studio shows an "Edit this take"
   action (emotion, style, paralinguistic tags) that sends the previous audio plus instructions to the sidecar.
   Hidden for every other model.

4. **Hardware fit for 24 GB models.** `fit.ts` already returns `too-heavy`; add a reason for "needs a 24 GB GPU"
   and make sure CPU fallback is **refused** (not just warned) for Drama 3, where the adapter cannot offload.

5. **Dialogue.** Map `[S1]`/`[S2]` (Dia) and speaker-labelled scripts (VibeVoice) onto the existing dialogue
   controls rather than adding a second dialogue UI.

Unit tests (`scripts/test-models.mjs`): conditional licence badge and acknowledgment freshness, attribution
surfaced in history, `edit` gating, 24 GB refusal reasons.

## 6. Phase 2 — Wave A: commercial English (cheapest, highest value)

| Model | Recipe | Adapter notes |
| --- | --- | --- |
| **Step-Audio-EditX** | Pinned source archive from `stepfun-ai/Step-Audio-EditX`, Python 3.12 (or 3.11 via uv if required), torch 2.8.0 | `synthesize` for clone/TTS; `edit` takes `{audio, instruction}`. Check its tokenizer/codec licences. |
| **Dia** | `nari-labs/dia` package or pinned source, torch 2.8.0 | Text uses `[S1]`/`[S2]` tags and `(laughs)` nonverbals; clone from a reference clip with transcript. English only. |
| **Orpheus 3B** | `orpheus-speech` without vLLM, or plain `transformers` + `snac`; **or** a GGUF through `llama-cpp-python` (CUDA wheel) | Pin the SNAC 24 kHz codec. Emotion tags `<laugh>`, `<sigh>` exposed through the Expression panel. Licence entry carries the Llama 3.2 terms. |
| **Pocket TTS** | `pocket-tts` package, CPU, no CUDA torch needed | Pin the **CC-BY-4.0** checkpoint only; do not use the CC-BY-NC 40M checkpoints or the sherpa-onnx conversion that adds a non-commercial clause. |

Each model follows the existing seven-step contract in `model-support.md` § "Extending a model", ending with
`node scripts/smoke-sidecar.mjs <id>` passing on Windows.

## 7. Phase 3 — Wave B: non-commercial models on runtimes we already have

| Model | Reuse | Work |
| --- | --- | --- |
| **Fish Audio S2 Pro** | OpenAudio S1-mini's fish-speech recipe | Move fish-speech to the commit that supports S2 Pro **(verify)**; make sure S1-mini still loads, or give each its own pack. Gated repo: HF token flow already exists. |
| **VoiceTut-TTS** | OmniVoice recipe (`omnivoice` 0.2.1) | Same adapter, different weights and its 15 built-in voices. Licence shown as **non-commercial, inherited from OmniVoice** until the author confirms otherwise. Set the Arabic variety default to Egyptian (`arz`). |

## 8. Phase 4 — Wave C: new runtimes

| Model | Runtime plan | Risk |
| --- | --- | --- |
| **Voxtral 4B TTS** | Plain `transformers` if Mistral's card supports it; otherwise `mistral-inference` **(verify)**. vLLM-Omni only on Linux. | Windows path may not exist → ship as **Linux-only** (tier C) rather than block the milestone. No cloning: voices list = the 20 presets. |
| **Higgs Audio v3 4B** | `boson-ai/higgs-audio` package with its `transformers` serve engine, not SGLang | Repo rename (`higgs-tts-3-4b`) → pin by revision hash. Show the creator grant as a condition, not as commercial permission. |
| **Fish Audio Drama 3** | New **native sidecar** kind: the Python adapter launches a pinned `audio.cpp` server binary (CUDA / Vulkan build) and proxies `synthesize`; weights = `Jmica/Drama-3-GGUF` Q3_K_S (18.93 GB) at a pinned revision | Needs a 24 GB GPU; refuse below 20 GB VRAM. Binary must be pinned by SHA-256 per platform. Same pattern can later serve dots.tts and other GGUF models. |

The native-binary pattern means adding `build.binaries` to a recipe in `runtimes.json` (URL, size, SHA-256 per
platform), extracted next to the venv and found by the adapter through `ctx`. No compiler on the user's machine.

## 9. Phase 5 — Wave D: research and deferred

- **VibeVoice:** only if a Microsoft-published checkpoint is available at a pinned revision **(verify)**; marked
  research-only, with long-form/multi-speaker mapped to the dialogue controls.
- **Magpie-Multilingual:** only after its licence is known. It depends on NeMo, which hits the same `pynini`
  problem SILMA has on Windows; reuse SILMA's shim approach.

## 10. Phase 6 — listening test and ratings

1. A fixed script set in `scripts/eval/`:
   - **English:** 20 lines — narration, dialogue, numbers/dates, a long paragraph, emotional delivery.
   - **Arabic:** 20 lines — fully diacritised MSA, undiacritised MSA, Egyptian colloquial, Quranic-app style
     prompts (e.g. «أحسنت، انتقل إلى الآية التالية»), numbers, Arabic–English code-switching.
2. `scripts/eval/run.mjs` generates every line with every installed model through the real supervisor, using one
   shared reference voice where the model clones, and writes loudness-normalised WAVs plus timings (real-time
   factor, peak VRAM).
3. A small blind A/B page (local HTML) for native listeners. Store votes; compute Bradley-Terry scores per
   language.
4. Update `rating` and `ratingNotes` from the results, with a link to the evidence file. Leaderboard positions
   are cited as context, not used as the rating.

## 11. Docs, tests and release

- `docs/model-support.md`: extend the shipped model matrix, add the native-binary runtime and the conditional
  licence gate.
- `THIRD_PARTY_NOTICES.md`: regenerate with `scripts/gen-notices.mjs`; include every attribution string.
- Tests that hard-code counts: the chooser and Runtime packs assertions in `scripts/test-electron.mjs` ("all 17
  models", "13 sidecar recipes") and `scripts/test-models.mjs` must read the count from the manifest instead of a
  literal.
- Support tiers in `runtimes.json`: every new pack starts at **C**; a model moves to **B** on Windows only after its
  smoke test has passed there.
- Run `npm.cmd run typecheck`, `npm.cmd test`, `npm.cmd run build`, `npm.cmd run test:e2e` before each wave merges.
  One pull request per wave.

## 12. Order and size

| Phase | Content | Size |
| --- | --- | --- |
| 0 | Verification for 11 models | M |
| 1 | Licence conditions, `edit` capability, 24 GB fit, tests | M |
| 2 | Wave A: Step-Audio-EditX, Dia, Orpheus, Pocket TTS | L |
| 3 | Wave B: Fish S2 Pro, VoiceTut | S |
| 4 | Wave C: Voxtral, Higgs v3, Drama 3 + native-binary runtime | L |
| 5 | Wave D: VibeVoice, Magpie (if cleared) | S–M |
| 6 | Arabic/English listening test and ratings | M |

Waves 2 and 3 can run in parallel once phase 1 has merged. Wave C goes last because it adds a runtime kind.

## 13. Risks

| Risk | Mitigation |
| --- | --- |
| A licence turns out stricter than the blogs said | Phase 0 gate; entries carry the licence ID, so a later change invalidates old acknowledgments |
| A model only runs through vLLM/SGLang | Ship Linux-only or defer; never ship a Windows entry that cannot speak |
| 24 GB models on 12 GB machines | Fit check refuses, with a reason; models stay visible |
| Disk: several new 5–20 GB packs | Shared uv cache already hard-links PyTorch; show total size before download |
| Voice cloning misuse | Keep the existing consent wording on reference clips; show each licence's no-impersonation clause in the condition list |
| Arabic support claimed but weak | The listening test decides the rating and whether the Arabic chip is shown as "experimental" |

## 14. Sources used for this proposal

- Artificial Analysis — [open-weights leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/open-weights), [multilingual arena announcement](https://x.com/ArtificialAnlys/status/2102490340678856997)
- [TTS Arena V2](https://tts-agi-tts-arena-v2.hf.space/) · [Arabic TTS Arena](https://huggingface.co/blog/Navid-AI/introducing-arabic-tts-arena)
- [Voxtral TTS (Mistral)](https://mistral.ai/news/voxtral-tts/) · [model card](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603)
- [Higgs Audio v3 TTS 4B](https://huggingface.co/bosonai/higgs-audio-v3-tts-4b) · [LMSYS post](https://www.lmsys.org/blog/2026-06-04-higgs-audio-v3-tts)
- [Fish Audio S2 Pro licence](https://huggingface.co/fishaudio/s2-pro/blob/main/LICENSE.md) · [Drama 3 licence](https://huggingface.co/fishaudio/drama-3)
- [Step-Audio-EditX](https://github.com/stepfun-ai/Step-Audio-EditX)
- [VoiceTut-TTS](https://github.com/MohammedAly22/VoiceTuT-TTS)
- Licence round-ups: [Cartesia](https://www.cartesia.ai/learn/open-source-tts), [Cekura](https://www.cekura.ai/blogs/open-source-tts), [yaps.ai](https://www.yaps.ai/blog/best-local-tts-models)
- VoiceStudio 0.5.10's licence inventory (`resources/backend/config/model_licenses.json`), for Drama 3's terms
