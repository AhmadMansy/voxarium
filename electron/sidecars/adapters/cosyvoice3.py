# SPDX-License-Identifier: AGPL-3.0-or-later
"""Fun-CosyVoice3 0.5B (Alibaba FunAudioLLM), run from the pinned CosyVoice and Matcha-TTS sources.

CosyVoice 3 has no built-in speakers: every voice is a reference clip. With a
transcript it continues the clip (zero-shot); without one it speaks
cross-lingually from the clip's timbre. An instruction from the Expression panel
(emotion, speed, volume, Chinese dialect) uses instruct2. TensorRT, vLLM and
fp16 stay off.
"""

SYSTEM = "You are a helpful assistant."


def check():
    import cosyvoice.cli.cosyvoice  # noqa: F401
    import matcha  # noqa: F401


class CosyVoice3:
    default_voice = "narrator"

    def __init__(self, ctx):
        import torch

        self.ctx = ctx
        device = ctx.placement(4)
        self.device_label = device
        if device == "cpu":
            # CosyVoice picks CUDA whenever it is available; a GPU too small for the model must be hidden from it.
            torch.cuda.is_available = lambda: False
        from cosyvoice.cli.cosyvoice import CosyVoice3 as Model

        ctx.set_stage(f"Loading CosyVoice 3 on {device.upper()}")
        self.model = Model(ctx.model_dir, load_trt=False, load_vllm=False, fp16=False)

    def voices(self):
        return [{"id": "narrator", "name": "Synthetic narrator", "language": "en", "description": "Apache-2.0 reference clip; add your own clips to clone them", "kind": "reference"}]

    def synthesize(self, request):
        import torch

        reference = self.ctx.reference_for(request.get("voice")) or self.ctx.default_reference()
        prompt = reference["audio"]
        text = request["text"]
        speed = float(request.get("speed") or 1.0)
        instruction = (request.get("instruction") or "").strip()
        if instruction:
            chunks = self.model.inference_instruct2(text, f"{SYSTEM} {instruction}<|endofprompt|>", prompt, stream=False, speed=speed)
        elif reference.get("text"):
            chunks = self.model.inference_zero_shot(text, f"{SYSTEM}<|endofprompt|>{reference['text']}", prompt, stream=False, speed=speed)
        else:
            chunks = self.model.inference_cross_lingual(f"{SYSTEM}<|endofprompt|>{text}", prompt, stream=False, speed=speed)
        audio = torch.cat([chunk["tts_speech"] for chunk in chunks], dim=-1)
        return audio, self.model.sample_rate


def load(ctx):
    return CosyVoice3(ctx)
