#!/usr/bin/env python3
"""Jawab dalam satu baris: apakah semua air sama, dan kenapa? Boleh lucu, boleh tajam, boleh puitis, asal satu baris dan langsung ke intinya.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Tidak sama: air hujan gratis dari langit, air mineral mahal di botol, dan air matamu paling asin karena dibayar dengan sabar."


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
