#!/usr/bin/env python3
"""Ayam Betutu Bali — one perfect Indonesian dish.

Writes a single authentic Balinese recipe to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable,
e.g. during a local run). Python 3.13, standard library only.
"""

import os

RECIPE = """AYAM BETUTU BALI — Ayam Kampung Utuh Bumbu Base Genep

Untuk 4 porsi. Bahan: 1 ekor ayam kampung (1,2 kg), 8 siung bawang merah, 5 siung bawang putih, 3 cm kunyit, 3 cm jahe, 3 cm lengkuas, 2 cm kencur, 5 cabai merah, 3 cabai rawit, 1 sdt ketumbar, 1/2 sdt merica, 2 batang serai, 4 lembar daun salam, 3 lembar daun jeruk, 1 sdt garam, 1 sdt gula merah, 2 sdm minyak, daun pisang.

Haluskan semua bumbu (base genep) dengan sedikit minyak; memarkan dulu serai dan sobek daun jeruk agar aromanya keluar. Lumuri ayam luar-dalam, diamkan 30 menit. Bungkus rapat dengan daun pisang, kukus api sedang 1 jam sampai daging empuk dan bumbu meresap. Buka bungkusan, panggang ayam di atas arang atau oven 200 C selama 15 menit sampai kulitnya kecokelatan dan harum.

Sajikan panas dengan nasi putih hangat, sambal matah, dan plecing kangkung. Aroma kunyit, serai, dan daun jeruk yang berasap dari daun pisang; kulitnya renyah, dagingnya lembut, pedas gurih, dan bumbunya menempel di setiap suapan."""


def validate(text: str) -> None:
    """Gate check: entry.txt must be UTF-8, 1-1000 chars, not only whitespace."""
    raw = text.encode("utf-8")
    raw.decode("utf-8")  # raises if not valid UTF-8
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only whitespace"


def main() -> None:
    validate(RECIPE)
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE)
            print(f"wrote {path} ({len(RECIPE)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
