from pathlib import Path


def load_text(file_path: str) -> str | None:
    try:
        path = Path(file_path)
        content = path.read_text(encoding="utf-8")
        return content.lstrip('\ufeff').strip()
    except Exception as e:
        print(f"Error: Unable to read file: {e}")
