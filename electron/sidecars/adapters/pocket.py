# SPDX-License-Identifier: AGPL-3.0-or-later
"""Pocket TTS (Kyutai), CPU only, from the verified local files.

pocket-tts ships one YAML config per language whose weight and tokenizer paths
point at the Hugging Face Hub. The adapter rewrites them to the files Voxarium
pinned and downloaded, so nothing is fetched at run time. Voices are the catalog
embeddings (each keeps the license of its source recording, listed in
kyutai/tts-voices) or reference clips.
"""

import os
import re

LANGUAGES = {"en": "english", "fr": "french", "de": "german", "pt": "portuguese", "it": "italian", "es": "spanish"}
NATIVE = {"estelle": "fr", "juergen": "de", "rafael": "pt", "giovanni": "it", "lola": "es", "daan": "nl"}


def check():
    import pocket_tts  # noqa: F401


class Pocket:
    default_voice = "alba"
    device_label = "cpu"

    def __init__(self, ctx):
        self.ctx = ctx
        self.models = {}
        self.states = {}
        ctx.set_stage("Loading Pocket TTS (English)")
        self._model("english")

    def _local_config(self, language):
        import pocket_tts

        source = os.path.join(os.path.dirname(pocket_tts.__file__), "config", f"{language}.yaml")
        with open(source, "r", encoding="utf-8") as handle:
            text = handle.read()
        folder = self.ctx.path("languages", language).replace("\\", "/")
        text = re.sub(r"(weights_path(?:_without_voice_cloning)?:\s*)hf://\S+", lambda m: f"{m.group(1)}{folder}/model.safetensors", text)
        text = re.sub(r"(tokenizer_path:\s*)hf://\S+/(tokenizer\.\w+)@\S+", lambda m: f"{m.group(1)}{folder}/{m.group(2)}", text)
        if "hf://" in text:
            raise RuntimeError(f"The {language} config still points at the Hub; this pocket-tts version is not supported.")
        target = self.ctx.path(f".voxarium-{language}.yaml")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
        return target

    def _model(self, language):
        if language not in self.models:
            from pocket_tts import TTSModel

            self.models[language] = TTSModel.load_model(config=self._local_config(language))
        return self.models[language]

    def voices(self):
        folder = self.ctx.path("languages", "english", "embeddings")
        names = sorted(name[: -len(".safetensors")] for name in os.listdir(folder) if name.endswith(".safetensors"))
        return [{"id": name, "name": name.replace("_", " ").title(), "language": NATIVE.get(name, "en")} for name in names]

    def _state(self, model, language, voice):
        key = (language, voice)
        if key not in self.states:
            reference = self.ctx.reference_for(voice)
            if reference is not None:
                source = reference["audio"]
            else:
                name = voice if voice and not voice.startswith("ref:") else self.default_voice
                source = self.ctx.path("languages", language, "embeddings", f"{name}.safetensors")
                if not os.path.isfile(source):
                    source = self.ctx.path("languages", "english", "embeddings", f"{name}.safetensors")
                if not os.path.isfile(source):
                    source = self.ctx.path("languages", language, "embeddings", f"{self.default_voice}.safetensors")
            self.states[key] = model.get_state_for_audio_prompt(source)
        return self.states[key]

    def synthesize(self, request):
        language = LANGUAGES.get((request.get("language") or "en").split("-")[0].lower(), "english")
        model = self._model(language)
        state = self._state(model, language, request.get("voice") or self.default_voice)
        audio = model.generate_audio(state, request["text"])
        return audio, model.sample_rate


def load(ctx):
    return Pocket(ctx)
