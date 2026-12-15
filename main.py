"""Ship the Friday-deploy one-liner to the output directory."""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    payload = source.read_bytes()
    if not payload.strip():
        raise SystemExit("the deploy line is blank")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    # /output is a mount: empty its contents, keep the directory itself.
    for child in target.iterdir():
        if child.is_file() and not child.name.startswith("."):
            child.unlink()
    (target / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
