# SPDX-License-Identifier: AGPL-3.0-or-later
"""Ming-3.0-tts 0.5B (Ant Group / inclusionAI), run from its pinned GitHub source.

Voices are the model's built-in English voices (the ``IP`` task) or reference
clips (zero-shot cloning). A delivery direction from the Expression panel runs
the ``FREEFORM`` task: with a clip the clip keeps the voice, without one the
direction chooses it. Text normalization needs pynini, which has no Windows
wheel, so it stays off; numbers are read as written.
"""

BUILT_IN = [
    ("US_Emma", "Emma", "en-US", "female", "American; assistants, narration, conversational"),
    ("UK_George", "George", "en-GB", "male", "British; audiobooks, formal announcements"),
    ("UK_Charlotte", "Charlotte", "en-GB", "female", "British; audiobooks, measured narration"),
]
# Chinese and English need no language ID; the five languages added in Ming-3.0 do.
NEEDS_LANGUAGE_ID = {"ja", "ko", "de", "fr", "es"}


def check():
    import ming_tts  # noqa: F401


class Ming:
    default_voice = "US_Emma"

    def __init__(self, ctx):
        from ming_tts import MingTTS

        self.ctx = ctx
        device = ctx.placement(3)
        self.device_label = device
        ctx.set_stage(f"Loading Ming-3.0-tts on {device.upper()}")
        self.model = MingTTS(ctx.model_dir, device="cuda:0" if device == "cuda" else "cpu", text_normalization=False)
        self.built_in = {key for key, *_rest in BUILT_IN}

    def voices(self):
        items = [
            {"id": key, "name": name, "language": locale, "gender": gender, "description": description}
            for key, name, locale, gender, description in BUILT_IN
        ]
        items.append({"id": "narrator", "name": "Synthetic narrator", "language": "en", "description": "Apache-2.0 reference clip; add your own clips to clone them", "kind": "reference"})
        return items

    def synthesize(self, request):
        text = request["text"]
        language = (request.get("language") or "en").split("-")[0].lower()
        kwargs = {"language_id": language if language in NEEDS_LANGUAGE_ID else None}
        instruction = (request.get("instruction") or "").strip()
        voice = request.get("voice") or self.default_voice
        reference = self.ctx.reference_for(voice)
        if reference is None and voice == "narrator":
            reference = self.ctx.default_reference()

        if reference is not None:
            # A transcript lets the model continue the clip acoustically; without one it
            # still follows the speaker embedding.
            kwargs.update(prompt_wav_path=reference["audio"], use_spk_emb=True)
            if reference.get("text"):
                kwargs["prompt_text"] = reference["text"]
            if instruction:
                wav = self.model.synthesize(task="FREEFORM", text=text, instruction=instruction, **kwargs)
            else:
                wav = self.model.synthesize(task="MULTILINGUAL" if kwargs["language_id"] else "TTS", text=text, **kwargs)
        elif instruction:
            # Freeform cannot be combined with a built-in voice: the direction picks the voice.
            wav = self.model.synthesize(task="FREEFORM", text=text, instruction=instruction, use_zero_spk_emb=True, **kwargs)
        else:
            ip = voice if voice in self.built_in else self.default_voice
            wav = self.model.synthesize(task="IP", text=text, controls={"ip": ip}, **kwargs)
        return wav, self.model.sample_rate


def load(ctx):
    return Ming(ctx)
