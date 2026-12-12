# SPDX-License-Identifier: AGPL-3.0-or-later
"""LFM3-Audio-2B (Liquid AI) through plain Transformers and the checkpoint's own remote code.

Text-to-speech uses the model card's system prompt, "Perform TTS in <language>
using a <gender> voice.", so the voices are a female and a male voice in every
language. The bundled Liquid codec decodes the audio codes at 24 kHz.
"""

# Voxarium language codes -> the language names the model card lists for TTS.
LANGUAGES = {
    "en": "American English", "en-us": "American English", "en-gb": "British English", "ar": "Arabic", "da": "Danish",
    "de": "German", "el": "Greek", "es": "Spanish", "fi": "Finnish", "fr": "French", "he": "Hebrew", "it": "Italian",
    "ja": "Japanese", "ko": "Korean", "nl": "Dutch", "pl": "Polish", "pt": "Portuguese", "sv": "Swedish", "tr": "Turkish",
    "zh": "Chinese",
}


def check():
    import transformers  # noqa: F401
    import librosa  # noqa: F401


class Lfm3:
    default_voice = "female"

    def __init__(self, ctx):
        import torch
        from transformers import AutoModelForMultimodalLM, AutoProcessor

        self.ctx = ctx
        device = ctx.placement(6)
        self.device = device
        self.device_label = device
        ctx.set_stage(f"Loading LFM3-Audio-2B on {device.upper()}")
        dtype = torch.bfloat16 if device == "cuda" else torch.float32
        self.model = AutoModelForMultimodalLM.from_pretrained(ctx.model_dir, dtype=dtype, device_map=device, trust_remote_code=True).eval()
        self.processor = AutoProcessor.from_pretrained(ctx.model_dir, trust_remote_code=True)
        self.codec = self.processor.audio_tokenizer.to(device=device).eval()

    def voices(self):
        return [
            {"id": "female", "name": "Female voice", "gender": "female", "description": "The model's female voice, in every language"},
            {"id": "male", "name": "Male voice", "gender": "male", "description": "The model's male voice, in every language"},
        ]

    def synthesize(self, request):
        import torch

        code = (request.get("language") or "en").lower()
        language = LANGUAGES.get(code) or LANGUAGES.get(code.split("-")[0], "American English")
        gender = "male" if request.get("voice") == "male" else "female"
        text = request["text"]
        conversation = [
            {"role": "system", "content": f"Perform TTS in {language} using a {gender} voice."},
            {"role": "user", "content": text},
            {"role": "assistant", "content": "<|audio_start|>"},
        ]
        inputs = self.processor.apply_chat_template(
            conversation, continue_final_message=True, tokenize=True, return_dict=True, return_tensors="pt"
        ).to(self.device)
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                # Generation stops at the end of speech; the budget only has to cover long lines.
                max_new_tokens=min(4096, max(256, len(text) * 2)),
                audio_temperature=float(request.get("temperature") or 1.0),
                audio_top_k=128,
                audio_repetition_penalty=1.1,
                audio_repetition_window=4096,
                return_dict_in_generate=True,
            )
            waveform = self.codec.decode(outputs.audio_codes[:1, :, : outputs.audio_lengths[0]]).audio_values[0]
        return waveform, 24000


def load(ctx):
    return Lfm3(ctx)
