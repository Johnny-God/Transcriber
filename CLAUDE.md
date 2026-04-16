# CLAUDE.md

## Project Overview

Transcriber is a Python CLI tool that batch-transcribes audio files using [faster-whisper](https://github.com/SYSTRAN/faster-whisper), an optimized implementation of OpenAI's Whisper speech-to-text model. It scans a directory for audio files, transcribes each one, saves the text output, and organizes processed files automatically.

## Repository Structure

```
Transcriber/
├── transcribe.py        # Main application (single-file CLI tool)
├── requirements.txt     # Python dependencies (faster-whisper)
└── CLAUDE.md            # This file
```

**Runtime-generated directories** (created in the input directory):
- `transcriptions/` -- saved `.txt` transcription output
- `transcribed/` -- audio files moved here after processing

## Setup

```bash
pip install -r requirements.txt
```

The only dependency is `faster-whisper`. On first run, the selected Whisper model weights are downloaded automatically.

## Usage

```bash
python transcribe.py [INPUT_DIR] [--model MODEL_SIZE]
```

- `INPUT_DIR` -- directory containing audio files (defaults to `.`)
- `--model` -- Whisper model size: `tiny`, `base`, `small`, `medium`, `large-v3` (defaults to `base`)

## Supported Audio Formats

`.mp3`, `.wav`, `.flac`, `.ogg`, `.m4a`, `.wma`, `.aac`, `.opus`, `.webm`, `.mp4`, `.mkv`

Defined in the `AUDIO_EXTENSIONS` set in `transcribe.py`.

## Architecture

Single-file application (`transcribe.py`, ~95 lines) with three functions:

| Function | Purpose |
|---|---|
| `get_audio_files(input_dir)` | Finds and returns sorted audio files from a directory |
| `transcribe_file(model, audio_path)` | Transcribes one file, returns concatenated text |
| `main()` | CLI entry point -- parses args, loads model, orchestrates workflow |

**Workflow**: parse args -> validate input dir -> create output dirs -> find audio files -> load Whisper model -> transcribe each file -> save `.txt` -> move audio to `transcribed/`

## Development Conventions

- **Language**: Python 3 (uses `pathlib.Path`, type hints, f-strings)
- **No build system**: run directly with `python transcribe.py`
- **No test suite**: no tests, pytest, or CI currently configured
- **No linter/formatter config**: no pyproject.toml, setup.py, or tool configs
- **Single dependency**: keep dependencies minimal
- **Style**: functions use type annotations for parameters and return types; module-level docstring documents CLI usage

## Key Implementation Details

- `faster_whisper.WhisperModel` is instantiated once and reused across all files
- Transcription segments are joined with spaces via `" ".join(segment.text.strip() ...)`
- Files are moved (not copied) after transcription using `shutil.move`
- The script exits with code 1 if the input directory is invalid, and code 0 if no audio files are found
