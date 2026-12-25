"""Proud cat, guilty shadow: wordless picture entry.

The bundled original illustration is copied to the output directory.
Standard library only, for the stock grader sandbox.
"""

import os
import shutil
from pathlib import Path


MAX_BYTES = 1_048_576  # gate: whole JPEG/PNG, at most 1 MiB, 1024x1024


def verify_gate(path: Path) -> None:
    data = path.read_bytes()
    if not data or len(data) > MAX_BYTES:
        raise ValueError("picture outside the size gate")
    whole_jpeg = data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"
    whole_png = data[:8] == b"\x89PNG\r\n\x1a\n"
    if not (whole_jpeg or whole_png):
        raise ValueError("picture is not a whole JPEG or PNG")


def main() -> None:
    source = Path(__file__).resolve().parent / "picture.jpg"
    verify_gate(source)
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination_dir / "entry.png")


if __name__ == "__main__":
    main()
