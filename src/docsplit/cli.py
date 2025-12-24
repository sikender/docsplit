import argparse
from pathlib import Path
import json
from docsplit.loaders import load_text
from docsplit.chunkers import fixed_length_chunk


def cli():
    parser = argparse.ArgumentParser(
        prog="docsplit",
        description="A simple tool to chunk text documents."
    )

    parser.add_argument(
        "input",
        type=str,
        help="Path to the input .txt file."
    )

    parser.add_argument(
        "--size",
        type=int,
        default=500,
        help="Chunk size in characters (default: 500)."
    )

    parser.add_argument(
        "--overlap",
        type=int,
        default=50,
        help="Overlap between chunks in characters (default: 50)."
    )

    parser.add_argument(
        "--output",
        type=str,
        default="output.json",
        help="Path to the output JSON file."
    )

    args = parser.parse_args()

    print(f"Loading file: {args.input}...")

    raw_text = load_text(args.input)

    if raw_text is None:
        return

    print(f"Successfully loaded {len(raw_text)} characters.")

    print(
        f"Chunking file (Size: {args.size}, Overlap: {args.overlap})")

    chunks = fixed_length_chunk(
        text=raw_text,
        size=args.size,
        overlap=args.overlap,
        source_name=Path(args.input).name
    )

    output = [c.to_dict() for c in chunks]

    output_path = Path(args.output)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print(f"Saved {len(chunks)} chunks to {output_path}.")
