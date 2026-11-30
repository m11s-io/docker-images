import argparse
from pathlib import Path

MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a reference WAV from a voice description on CPU.")
    parser.add_argument("--description", required=True, help="How the voice should sound.")
    parser.add_argument("--text", required=True, help="The words the voice should say.")
    parser.add_argument("--language", default="Auto", help="Spoken language (default: Auto).")
    parser.add_argument(
        "--dtype",
        choices=("bfloat16", "float32"),
        default="bfloat16",
        help="CPU precision (default: bfloat16).",
    )
    parser.add_argument("--output", type=Path, default=Path("voice.wav"), help="Output WAV path.")
    args = parser.parse_args()
    if not args.description.strip() or not args.text.strip():
        parser.error("--description and --text must contain text")

    import soundfile
    import torch
    from qwen_tts import Qwen3TTSModel

    model = Qwen3TTSModel.from_pretrained(
        MODEL, device_map="cpu", dtype=getattr(torch, args.dtype), attn_implementation="sdpa"
    )
    audio, sample_rate = model.generate_voice_design(
        text=args.text, language=args.language, instruct=args.description
    )
    soundfile.write(args.output, audio[0], sample_rate, format="WAV", subtype="PCM_16")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
