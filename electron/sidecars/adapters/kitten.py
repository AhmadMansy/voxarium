# SPDX-License-Identifier: AGPL-3.0-or-later
"""Kitten TTS 2 Mini (KittenML): the int8 ONNX graph on ONNX Runtime, CPU only.

Voices are per-language voice packs. The English voices also speak German,
Spanish, Italian, Portuguese and Russian under the same name; any other
combination falls back to the requested language's first voice.
"""


def check():
    import kittenml  # noqa: F401
    import onnxruntime  # noqa: F401


class Kitten:
    device_label = "cpu"

    def __init__(self, ctx):
        from kittenml import KittenTTS

        ctx.set_stage("Loading Kitten TTS 2 Mini (ONNX, int8)")
        # A local directory: kittenml reads config.json from it and never calls the Hub.
        self.tts = KittenTTS(ctx.model_dir, weights="int8")
        self.index = {}
        for voice in self.tts.voices():
            self.index[f"{voice['language']}_{voice['key']}"] = voice
        english = [key for key, voice in self.index.items() if voice["language"] == "en"]
        self.default_voice = english[0] if english else next(iter(self.index))

    def voices(self):
        items = []
        for key, voice in self.index.items():
            description = voice.get("description") or ""
            gender = "female" if "(female)" in description.lower() else "male" if "(male)" in description.lower() else None
            items.append({"id": key, "name": voice["name"], "language": voice["language"], "gender": gender, "description": description})
        return items

    def synthesize(self, request):
        language = (request.get("language") or "en").split("-")[0].lower()
        if language not in self.tts.languages:
            language = "en"
        voice = self.index.get(request.get("voice") or "") or self.index[self.default_voice]
        speed = float(request.get("speed") or 1.0)
        try:
            audio = self.tts.generate(request["text"], voice=voice["name"], language=language, speed=speed)
        except ValueError:
            # The voice does not speak this language: use the language's own first voice.
            audio = self.tts.generate(request["text"], language=language, speed=speed)
        return audio, self.tts.sample_rate


def load(ctx):
    return Kitten(ctx)
