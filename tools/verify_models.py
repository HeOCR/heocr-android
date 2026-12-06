#!/usr/bin/env python3
"""Verify locally supplied model files. This command never downloads models."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

MANIFEST = Path(__file__).resolve().parent.parent / "models" / "manifest.json"


def verify(directory: Path, manifest: Path = MANIFEST) -> list[str]:
    entries = json.loads(manifest.read_text(encoding="utf-8"))["models"]
    errors = []
    for entry in entries:
        path = directory / entry["file"]
        try:
            digest = hashlib.sha256()
            size = 0
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    size += len(chunk)
                    digest.update(chunk)
            if size != entry["size"] or digest.hexdigest() != entry["sha256"]:
                errors.append(f'{entry["name"]}: size or SHA-256 mismatch')
        except OSError as exc:
            errors.append(f'{entry["name"]}: {exc.strerror}')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing the model files")
    args = parser.parse_args()
    try:
        errors = verify(args.directory)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Cannot read model manifest: {exc}", file=sys.stderr)
        return 1
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("All pinned models verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
