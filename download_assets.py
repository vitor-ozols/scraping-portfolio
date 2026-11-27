"""Download a CSV manifest of HTTP assets to a local directory."""

import argparse
import csv
import shutil
import sys
from pathlib import Path, PureWindowsPath
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit
from urllib.request import urlopen


def download(url, destination):
    with urlopen(url, timeout=30) as response:
        with NamedTemporaryFile(dir=destination.parent, delete=False) as temporary:
            temporary_path = Path(temporary.name)
            try:
                shutil.copyfileobj(response, temporary)
                temporary.close()
                temporary_path.replace(destination)
            finally:
                temporary_path.unlink(missing_ok=True)


def read_manifest(manifest):
    with manifest.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"url", "filename"} <= set(reader.fieldnames or []):
            raise ValueError("The manifest must include url and filename columns.")

        entries = {}
        used_names = set()
        for line, row in enumerate(reader, start=2):
            url = (row["url"] or "").strip()
            name = (row["filename"] or "").strip()
            address = urlsplit(url)
            if address.scheme not in {"http", "https"} or not address.hostname:
                raise ValueError(f"Line {line}: expected an HTTP(S) URL.")
            if (
                not name
                or name in {".", ".."}
                or any(char in name for char in '/\\:<>|"*?')
                or name.endswith(".")
                or PureWindowsPath(name).is_reserved()
            ):
                raise ValueError(f"Line {line}: expected a simple filename.")
            if name.casefold() in used_names:
                raise ValueError(f"Line {line}: duplicate filename {name!r}.")
            entries[name] = url
            used_names.add(name.casefold())
        return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    try:
        entries = read_manifest(args.manifest)
        args.output_dir.mkdir(parents=True, exist_ok=True)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    failures = 0
    for name, url in entries.items():
        try:
            download(url, args.output_dir / name)
            print(name)
        except OSError as error:
            print(f"{name}: {error}", file=sys.stderr)
            failures += 1
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
