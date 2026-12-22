"""
Prépare les images de zellige pour la LoRA.

Entrée  : data/raw/  (images déjà recadrées à la main)
          Noms attendus : train_<photo>_<lettre>.jpg  ou  test_<photo>_<lettre>.jpg
          ex. train_0018_a.jpg, train_0018_b.jpg, test_009_a.jpg
Sortie  : data/processed/train/*.png  et  data/processed/test/*.png  (512x512)
          data/captions.csv  (modèle de légendes à compléter)

Lancer depuis la racine du dépôt :  python src/prepare_images.py
"""
import csv
import hashlib
from pathlib import Path

from PIL import Image

RAW = Path("data/raw")
OUT = Path("data/processed")
SIZE = 512
EXTS = {".jpg", ".jpeg", ".png", ".webp"}

for split in ("train", "test"):
    (OUT / split).mkdir(parents=True, exist_ok=True)

files = sorted(p for p in RAW.iterdir() if p.suffix.lower() in EXTS)
if not files:
    raise SystemExit("Aucune image trouvée dans data/raw")

seen = {}
rows = []
counts = {"train": 0, "test": 0}

for p in files:
    split = p.name.split("_")[0].lower()
    if split not in counts:
        print(f"[IGNORÉ]  {p.name} : le nom doit commencer par train_ ou test_")
        continue

    digest = hashlib.md5(p.read_bytes()).hexdigest()
    if digest in seen:
        print(f"[DOUBLON] {p.name} est identique à {seen[digest]} : ignoré")
        continue
    seen[digest] = p.name

    img = Image.open(p).convert("RGB")
    w, h = img.size
    if min(w, h) < SIZE:
        print(f"[ATTENTION] {p.name} fait {w}x{h} (< {SIZE}px) : risque de flou")

    # recadrage carré centré si l'image n'est pas carrée
    s = min(w, h)
    left, top = (w - s) // 2, (h - s) // 2
    if (w, h) != (s, s):
        print(f"[INFO]    {p.name} n'est pas carrée ({w}x{h}) : recadrage central")
    img = img.crop((left, top, left + s, top + s)).resize((SIZE, SIZE), Image.LANCZOS)

    counts[split] += 1
    name = f"zellige_{split}_{counts[split]:03d}.png"
    img.save(OUT / split / name)
    rows.append((split, name, p.name))

with open("data/captions.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.writer(f)
    wr.writerow(["groupe", "fichier", "source", "legende"])
    for split, name, src in rows:
        wr.writerow([split, name, src, "a zllg zellige mosaic with "])

print(f"\nTerminé : {counts['train']} images train, {counts['test']} images test")
print("Légendes à compléter dans data/captions.csv")