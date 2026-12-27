"""Render selected narration lines through a local Voice Studio instance."""
import argparse
import json
import subprocess
import wave
from pathlib import Path

import requests

API = "http://127.0.0.1:3900"


def generate(text, language, reference, transcript, seed):
    response = requests.post(
        API + "/generate",
        data={"engine": "omnivoice", "language": language, "seed": seed,
              "text": text, "ref_text": transcript},
        files={"ref_audio": ("ref.wav", reference, "audio/wav")}, timeout=180)
    response.raise_for_status()
    return response.content


def save_clip(target, audio):
    trim = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence="
    temp = target.with_suffix(".part.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "pipe:0", "-af",
                    f"{trim}0.03,areverse,{trim}0.08,areverse", "-ac", "1", "-ar", "24000",
                    temp], input=audio, check=True)
    with wave.open(str(temp)) as clip:
        duration = clip.getnframes() / clip.getframerate()
    if duration < 0.1:
        raise ValueError(f"Empty voice clip for {target}")
    temp.replace(target)
    print(target.name, round(duration, 3), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("studio", type=Path, help="Video project with narracao.json and audio/voz-ref.wav")
    parser.add_argument("lines", type=Path, help="Episode JSON mapping clip IDs to spoken text")
    parser.add_argument("ids", nargs="*", help="Regenerate only these IDs, default generates missing files")
    parser.add_argument("--seed", default=20261024, type=int)
    args = parser.parse_args()
    config = json.loads((args.studio / "narracao.json").read_text(encoding="utf-8-sig"))
    transcript = config["voz"]["ref_text"]
    reference = (args.studio / "audio/voz-ref.wav").read_bytes()
    lines = json.loads(args.lines.read_text(encoding="utf-8-sig"))
    folder = args.lines.parent / "voice"
    folder.mkdir(exist_ok=True)
    for key in args.ids or lines:
        if not key.isascii() or not key.isalnum() or not lines[key].strip():
            parser.error(f"Invalid clip ID or empty line for {key}")
        target = folder / f"{key}.wav"
        if target.exists() and not args.ids:
            continue
        language = "en" if key.startswith("game") else "pt"
        save_clip(target, generate(lines[key], language, reference, transcript, args.seed))


if __name__ == "__main__":
    main()
