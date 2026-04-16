#!/usr/bin/env python3
"""
Transcribe all audio files in a directory using faster-whisper.

Usage:
    python transcribe.py [INPUT_DIR] [--model MODEL_SIZE]

Audio files are transcribed and the resulting text is saved to a
'transcriptions/' folder. Once transcribed, the audio files are moved
to a 'transcribed/' folder.
"""

import argparse
import shutil
import sys
from pathlib import Path

from faster_whisper import WhisperModel

AUDIO_EXTENSIONS = {
    ".mp3", ".wav", ".flac", ".ogg", ".m4a", ".wma",
    ".aac", ".opus", ".webm", ".mp4", ".mkv",
}


def get_audio_files(input_dir: Path) -> list[Path]:
    """Return a sorted list of audio files in input_dir."""
    return sorted(
        p for p in input_dir.iterdir()
        if p.is_file() and p.suffix.lower() in AUDIO_EXTENSIONS
    )


def transcribe_file(model: WhisperModel, audio_path: Path) -> str:
    """Transcribe a single audio file and return the full text."""
    segments, _ = model.transcribe(str(audio_path))
    return " ".join(segment.text.strip() for segment in segments)


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files using faster-whisper."
    )
    parser.add_argument(
        "input_dir",
        nargs="?",
        default=".",
        help="Directory containing audio files (default: current directory)",
    )
    parser.add_argument(
        "--model",
        default="base",
        help="Whisper model size: tiny, base, small, medium, large-v3 (default: base)",
    )
    args = parser.parse_args()

    input_dir = Path(args.input_dir).resolve()
    if not input_dir.is_dir():
        print(f"Error: '{input_dir}' is not a directory.")
        sys.exit(1)

    transcriptions_dir = input_dir / "transcriptions"
    transcribed_dir = input_dir / "transcribed"
    transcriptions_dir.mkdir(exist_ok=True)
    transcribed_dir.mkdir(exist_ok=True)

    audio_files = get_audio_files(input_dir)
    if not audio_files:
        print(f"No audio files found in '{input_dir}'.")
        sys.exit(0)

    print(f"Found {len(audio_files)} audio file(s). Loading model '{args.model}'...")
    model = WhisperModel(args.model)

    for i, audio_path in enumerate(audio_files, start=1):
        print(f"[{i}/{len(audio_files)}] Transcribing: {audio_path.name}")

        text = transcribe_file(model, audio_path)

        # Save transcription text
        txt_path = transcriptions_dir / f"{audio_path.stem}.txt"
        txt_path.write_text(text, encoding="utf-8")
        print(f"  -> Saved transcription to {txt_path.name}")

        # Move audio file to transcribed folder
        dest = transcribed_dir / audio_path.name
        shutil.move(str(audio_path), str(dest))
        print(f"  -> Moved audio to transcribed/{audio_path.name}")

    print("Done.")


if __name__ == "__main__":
    main()
