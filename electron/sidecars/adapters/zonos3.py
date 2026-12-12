# SPDX-License-Identifier: AGPL-3.0-or-later
"""ZONOS3-Mini (Zyphra) through plain Transformers and the checkpoint's own remote code.

Voices are the 27 release voices in voices.json (each one speaks every language)
or reference clips, which clone through the MECT-B2 speaker embedding. Output is
44.1 kHz; the server resamples it.
"""

import json
import os

# Voxarium language codes -> ZONOS3 request codes (README "Languages").
REQUEST_CODES = {"en": "en_us", "en-gb": "en_gb", "fr": "fr_fr", "pt": "pt_br", "zh": "cmn"}
LOCALES = {"English": "en", "French": "fr", "German": "de", "Hindi": "hi", "Italian": "it", "Korean": "ko", "Mandarin Chinese": "zh", "Portuguese": "pt", "Spanish": "es", "Telugu": "te"}


def check():
    import transformers  # noqa: F401
    import soundfile  # noqa: F401


class Zonos3:
    default_voice = "Savannah"

    def __init__(self, ctx):
        import torch
        from transformers import AutoModel

        self.ctx = ctx
        device = ctx.placement(3)
        self.device_label = device
        ctx.set_stage(f"Loading ZONOS3-Mini on {device.upper()}")
        # The LM ships in bfloat16; float32 gives the reference numerics on the CPU.
        dtype = torch.bfloat16 if device == "cuda" else torch.float32
        self.model = AutoModel.from_pretrained(ctx.model_dir, trust_remote_code=True, dtype=dtype).to(device).eval()
        with open(os.path.join(ctx.model_dir, "voices.json"), "r", encoding="utf-8") as handle:
            self.catalog = json.load(handle)
        self.embeddings = {}

    def voices(self):
        items = []
        for name, info in self.catalog.items():
            style = info.get("style")
            description = f"{info.get('language', '')}{', ' + style if style and style != '—' else ''}"
            items.append({"id": name, "name": name, "language": LOCALES.get(info.get("language"), None), "gender": info.get("gender"), "description": description})
        return items

    def _speaker(self, voice):
        reference = self.ctx.reference_for(voice)
        if reference is None:
            return {"voice": voice if voice in self.catalog else self.default_voice}
        if voice not in self.embeddings:
            import soundfile as sf

            wav, rate = sf.read(reference["audio"], dtype="float32", always_2d=True)
            self.embeddings[voice] = self.model.embed_speaker(wav.T, rate)
        return {"speaker_embedding": self.embeddings[voice]}

    def synthesize(self, request):
        language = (request.get("language") or "en").lower()
        code = REQUEST_CODES.get(language, REQUEST_CODES.get(language.split("-")[0], language.split("-")[0]))
        kwargs = self._speaker(request.get("voice") or self.default_voice)
        if request.get("temperature"):
            kwargs["temperature"] = float(request["temperature"])
        if request.get("seed") is not None:
            kwargs["seed"] = int(request["seed"])
        out = self.model.generate(request["text"], language=code, **kwargs)
        return out.waveform, out.sampling_rate


def load(ctx):
    return Zonos3(ctx)
