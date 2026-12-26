import os
import sys
from pathlib import Path

TEXT = "I died at 12% running your battery saver. It spent the night redesigning its icon."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
