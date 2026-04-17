#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from faster_whisper import WhisperModel


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Transcribe audio with faster-whisper.")
    parser.add_argument("input", type=Path, help="Path to the input audio file")
    parser.add_argument(
        "--model",
        default="turbo",
        help="Model name to use, for example tiny, small, medium, large-v3, or turbo",
    )
    parser.add_argument(
        "--compute-type",
        default="float16",
        help="Compute type for inference, for example float16 or int8_float16",
    )
    parser.add_argument(
        "--device",
        default="cuda",
        help="Device to use, usually cuda or cpu",
    )
    parser.add_argument(
        "--language",
        default="ja",
        help="Input language code. Defaults to ja for Japanese transcription.",
    )
    parser.add_argument(
        "--task",
        choices=("transcribe", "translate"),
        default="transcribe",
        help="Whisper task. Use transcribe to keep Japanese output in native script.",
    )
    parser.add_argument(
        "--beam-size",
        type=int,
        default=5,
        help="Beam size for decoding",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional text output path",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if not args.input.exists():
        raise SystemExit(f"Input file not found: {args.input}")

    model = WhisperModel(
        args.model,
        device=args.device,
        compute_type=args.compute_type,
    )

    segments, info = model.transcribe(
        str(args.input),
        beam_size=args.beam_size,
        language=args.language,
        task=args.task,
    )
    segment_list = list(segments)

    lines = [
        f"# language={info.language} probability={info.language_probability:.4f}",
    ]
    lines.extend(
        f"[{segment.start:8.2f}s -> {segment.end:8.2f}s] {segment.text.strip()}"
        for segment in segment_list
    )
    output_text = "\n".join(lines)

    if args.output is not None:
        args.output.write_text(output_text + "\n", encoding="utf-8")
        print(f"Wrote transcript to {args.output}")
    else:
        print(output_text)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
