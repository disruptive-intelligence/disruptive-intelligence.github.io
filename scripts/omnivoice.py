"""Narration française par OmniVoice GGUF, référence synthétique du test masculin."""
import argparse
import os
import subprocess
import tempfile
import wave
from datetime import date
from pathlib import Path

from journal import narration, long_narration

VOICE = Path("data/omnivoice")


def render(line, output, engine, models):
    subprocess.run([
        engine, "--model", models / "omnivoice-base-Q8_0.gguf",
        "--codec", models / "omnivoice-tokenizer-Q8_0.gguf",
        "--lang", "French", "--seed", "42", "--steps", "12",
        "--ref-wav", VOICE / "louis.wav", "--ref-text", VOICE / "louis.txt",
        "-o", output,
    ], input=line.encode("utf8"), check=True, timeout=1200)


def assemble(files, dest, ffmpeg):
    pcm = bytearray()
    marks = []
    for i, path in enumerate(files):
        if i % 5 == 0:
            marks.append(round(len(pcm) / 48000, 2))
        with wave.open(str(path)) as audio:
            if (audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) != (24000, 1, 2):
                raise ValueError(f"Format incorrect : {path}")
            data = audio.readframes(audio.getnframes())
            if not 24000 <= len(data) <= 48000 * 100 or not any(data):
                raise ValueError(f"Passage invalide : {path}")
            pcm.extend(data + bytes(16800))
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        output = Path(tmp) / "journal.mp3"
        subprocess.run([ffmpeg, "-v", "error", "-f", "s16le", "-ar", "24000", "-ac", "1",
                        "-i", "-", "-af", "loudnorm=I=-17:TP=-2:LRA=9", "-ar", "44100",
                        "-b:a", "112k", output], input=pcm, check=True, timeout=90)
        if len(marks) == 4:
            dest.with_suffix(".txt").write_text(" ".join(map(str, marks)), encoding="ascii")
        os.replace(output, dest)
    print(f"{dest} · {len(pcm) / 48000:.1f} s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("--part", type=int, choices=range(12))
    parser.add_argument("--engine", default="omnivoice-tts")
    parser.add_argument("--models", type=Path, default=Path(".cache/omni"))
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--work", type=Path, default=Path("segments"))
    args = parser.parse_args()
    args.work.mkdir(exist_ok=True, parents=True)
    source = args.brief.read_text(encoding="utf-8")
    day = date.fromisoformat(args.brief.stem)
    for long, script in [(False, narration), (True, long_narration)]:
        if args.part is not None and (args.part >= 2) != long:
            continue
        lines = script(source, day)
        stem = f"{day}-louis" + ("-long" if long else "")
        files = [args.work / f"{stem}-{i:02}.wav" for i in range(len(lines))]
        if args.part is None:
            assemble(files, Path(".cache/louis") / (stem + ".mp3"), args.ffmpeg)
        else:
            for i, line in enumerate(lines):
                if (2 + i // 2 if long else i % 2) == args.part:
                    render(line, files[i], args.engine, args.models)


if __name__ == "__main__":
    main()
