# docsplit

A simple and efficient command-line tool for chunking text documents into smaller, overlapping segments.

## Features

- **Fixed-length chunking**: Split text into chunks of a specified character size using [`fixed_length_chunk`](src/docsplit/chunkers/fixed.py)
- **Configurable overlap**: Control the overlap between consecutive chunks to maintain context
- **JSON output**: Export chunks with metadata in a structured JSON format
- **Metadata tracking**: Each chunk includes source file, character positions, and chunking strategy information via the [`Chunk`](src/docsplit/models.py) model
- **UTF-8 with BOM support**: Automatically handles UTF-8 files with byte order marks

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for build and dependency management.

To install the CLI globally on your system:

```bash
uv tool install .
```

After installation, you can run `docsplit` from anywhere.

## Usage

Basic usage:

```bash
docsplit data/sample.txt
```

With custom options:

```bash
docsplit data/sample.txt --size 100 --overlap 5 --output chunks.json
```

### Command-line Arguments

- `input`: Path to the input `.txt` file (required)
- `--size`: Chunk size in characters (default: 500)
- `--overlap`: Overlap between chunks in characters (default: 50)
- `--output`: Path to the output JSON file (default: output.json)

### Example

```bash
docsplit data/sample.txt --size 1000 --overlap 100 --output my_chunks.json
```

This command will:
1. Load the text from [data/sample.txt](data/sample.txt) using [`load_text`](src/docsplit/loaders/text_loader.py)
2. Split it into chunks of 1000 characters each
3. Create 100-character overlaps between consecutive chunks
4. Save the results to `my_chunks.json`

## Output Format

The output is a JSON array where each `Chunk` contains:

```json
{
  "text": "The chunk text content...",
  "index": 0,
  "metadata": {
    "source": "sample.txt",
    "start_char": 0,
    "end_char": 500,
    "strategy": "fixed"
  }
}
```
## Development

Run the tool in development mode:

```bash
uv run docsplit data/sample.txt
```

## License
[MIT](https://choosealicense.com/licenses/mit/)
