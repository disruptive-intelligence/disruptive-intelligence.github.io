"""Journal du dernier brief, sur CPU. Ne publie le MP3 qu'après encodage complet."""
import argparse
import os
import re
import subprocess
import tempfile
from datetime import date
from pathlib import Path

import yaml

MONTHS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
DAYS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()
ACRONYMS = {"UE": "Union européenne", "RDC": "République démocratique du Congo",
            "IA": "intelligence artificielle", "FSB": "F S B", "ONU": "Organisation des Nations unies"}


def oral(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_~\x60]", "", text).replace("'", "’")
    text = re.sub(r"\b(?:UE|RDC|IA|FSB|ONU)\b", lambda m: ACRONYMS[m[0]], text)
    return re.sub(r"\s+", " ", text.replace(" %", " pour cent")).strip()


def narration(source, day):
    _, header, body = source.split("---\n", 2)
    meta = yaml.safe_load(header)
    if str(meta["date"]) != day.isoformat() or meta["kind"] != "veille":
        raise ValueError("Édition incohérente")
    match = re.search(r"""^!!! abstract "L['’]essentiel"\n\n((?:    [-*] .+\n?)+)""", body, re.M)
    points = [line[6:] for line in match[1].splitlines()] if match else []
    if not 3 <= len(points) <= 5:
        raise ValueError("L’essentiel absent ou incomplet")
    script = meta.get("journal_audio")
    lines = script.splitlines() if isinstance(script, str) else []
    if len(lines) != len(points) or not all(t.strip() and len(t) <= 500 for t in lines):
        print("Journal absent ou incomplet, lecture de L’essentiel.")
        lines = points
    count = {3: "trois", 4: "quatre", 5: "cinq"}[len(lines)]
    intro = (f"Bonjour. Nous sommes le {DAYS[day.weekday()]} "
             f"{'premier' if day.day == 1 else day.day} {MONTHS[day.month - 1]} {day.year}. "
             f"Voici les {count} points à retenir ce matin.")
    return [intro, *map(oral, lines)]


def generate(brief, engine, ffmpeg):
    lines = narration(brief.read_text(encoding="utf-8"), date.fromisoformat(brief.stem))
    dest = Path(".cache/journal") / (brief.stem + ".mp3")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        pcm = bytearray()
        for i, line in enumerate(lines):
            wav = Path(tmp) / f"{i}.wav"
            subprocess.run([engine, "generate", "--language", "french", "--voice", "estelle",
                            "--text", line, "--output-path", wav], check=True, timeout=100)
            audio = subprocess.check_output([ffmpeg, "-v", "error", "-i", wav, "-ar", "24000",
                                             "-ac", "1", "-f", "s16le", "-"], timeout=20)
            if not 24000 <= len(audio) <= 48000 * 60:
                raise ValueError(f"Durée anormale du passage {i}")
            pcm.extend(audio + bytes(19200))
        output = Path(tmp) / "journal.mp3"
        subprocess.run([ffmpeg, "-v", "error", "-f", "s16le", "-ar", "24000", "-ac", "1",
                        "-i", "-", "-af", "loudnorm=I=-17:TP=-2:LRA=9", "-ar", "44100",
                        "-b:a", "112k", output], input=pcm, check=True, timeout=30)
        os.replace(output, dest)
    print(f"{dest} · {len(pcm) / 48000:.1f} s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("--engine", default="pocket-tts")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    generate(args.brief, args.engine, args.ffmpeg)
