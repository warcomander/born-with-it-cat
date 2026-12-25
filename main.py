#!/usr/bin/env python3
"""Born With It — the plant was always on his head. Probably.

Writes the finished illustration to /output/entry.png (JPEG bytes).
The picture: a chubby orange tabby sits proudly beside an overturned
terracotta flowerpot, wearing the entire uprooted plant like a wig,
roots dangling like bangs, one soil-covered paw raised to his chest
in a solemn oath of innocence, muddy pawprints everywhere. No words.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "born-with-it-cat.jpg")
DESTINATION = "/output/entry.png"
GATE_CAP_BYTES = 1048576


def load_illustration(path=SOURCE):
    with open(path, "rb") as src:
        data = src.read()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("born-with-it-cat.jpg is not a whole JPEG image")
    if len(data) > GATE_CAP_BYTES:
        raise ValueError("born-with-it-cat.jpg exceeds the 1 MiB gate cap")
    if len(data) < 10000:
        raise ValueError("born-with-it-cat.jpg is suspiciously small")
    if b"JFIF" not in data[:32]:
        raise ValueError("born-with-it-cat.jpg lacks a JFIF header")
    return data


def render(destination=DESTINATION):
    data = load_illustration()
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as out:
        out.write(data)
    return len(data)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    destination = argv[0] if argv else DESTINATION
    size = render(destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
