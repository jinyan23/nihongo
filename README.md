# Nihongo Transcription Setup

Disclaimer: This code was created with Codex GPT-5.4 and is intended solely for transcribing Japanese audio files into text for Japanese language learning.

`faster-whisper` is installed in `.venv` with CUDA 12 runtime libraries from NVIDIA Python packages.

## Use it

```bash
cd /home/jyzhang/nihongo
source scripts/faster-whisper-env.sh
python scripts/transcribe.py path/to/audio.m4a --model turbo --output transcript-ja.txt
```

By default, `scripts/transcribe.py` now assumes Japanese input with `--language ja` and uses `--task transcribe`, so the output stays in Japanese script such as hiragana, katakana, and kanji.

If you ever want English translation instead, override the task explicitly:

```bash
python scripts/transcribe.py path/to/audio.m4a --task translate --output transcript-en.txt
```

The first time you use a new model, it will be downloaded into `.cache/faster-whisper`.

## Local ffmpeg

This repo includes a local `ffmpeg` wrapper backed by `imageio-ffmpeg`:

```bash
./scripts/ffmpeg -version
```

## System packages

Your system `ffmpeg` and `nvcc` are installed and available.
