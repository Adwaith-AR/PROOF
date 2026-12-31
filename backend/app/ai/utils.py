from pathlib import Path

def read_text_file(path:str) -> str:
    """Return the file's text, or raise a clear error that it can't be read."""
    file_path = Path(path)

    try:
        with file_path.open("r", encoding="utf-8") as f:
            return f.read()

    except FileNotFoundError:
        raise FileNotFoundError(f"No file found at {file_path}")

    except UnicodeDecodeError:
        raise ValueError(f"File is not valid UTF-8 text: {file_path}")

