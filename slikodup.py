import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from scipy.fft import dctn


def hash_slike(pot):
    with Image.open(pot) as img:
        img = ImageOps.exif_transpose(img).convert("L").resize((32, 32), Image.Resampling.LANCZOS)
    F = dctn(np.asarray(img, dtype=float), norm="ortho")[:8, :8]
    h = 0
    for b in (F > np.median(F)).flatten():
        h = (h << 1) | int(b)
    return h


def hamming(a, b):
    return bin(a ^ b).count("1")


mapa = sys.argv[1]
prag = int(sys.argv[2]) if len(sys.argv) > 2 else 10

koncnice = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
slike = [p for p in Path(mapa).rglob("*") if p.suffix.lower() in koncnice]
print(f"Najdenih slik: {len(slike)}")

skupine = []
for p in slike:
    try:
        h = hash_slike(p)
    except Exception as e:
        print(f"Preskočeno {p}: {e}")
        continue
    for s in skupine:
        if hamming(h, s[0][1]) <= prag:
            s.append((p, h))
            break
    else:
        skupine.append([(p, h)])

dvojniki = [s for s in skupine if len(s) > 1]
if not dvojniki:
    print("Dvojnikov ni.")
for n, s in enumerate(dvojniki, 1):
    print(f"\nSkupina {n}:")
    for p, _ in s:
        print(f"  {p}")