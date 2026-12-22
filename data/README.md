# Fiche des données : zellige marocain

## Objectif
Jeu de 21 images d'un seul concept, le **zellige marocain** (mosaïque de carreaux émaillés), pour adapter Stable Diffusion 1.5 avec une LoRA. Mot déclencheur : `zllg`.

## Composition
- 21 images en 512x512 : **16 train** et **5 test**.
- 10 photos sources, toutes de Wikimedia Commons. Chaque photo a été recadrée à la main en 1 à 3 carrés.
- Règle anti-fuite : tous les recadrages d'une même photo sont dans le **même groupe**.
- Train : photos 0017, 0019, 0021, 002, 004, 005, 006. Test : photos 0014, 0015, 0018.
- Légendes courtes en anglais, rédigées à la main : `a zllg zellige mosaic with <couleurs et formes>`.

## Fichiers
- `captions.csv` : groupe, fichier, source, légende.
- `licences.csv` : une ligne par image (auteur, page Commons, licence).
- `sources_photos.csv` : photo d'origine et adresse de sa page.
- Les images ne sont pas dans le dépôt. `src/prepare_images.py` recrée `data/processed/` à partir de `data/raw/`.

## Traitement
Les images ont été **modifiées** : recadrage en carré puis réduction à 512x512 (`src/prepare_images.py`). Les images dérivées gardent la licence CC BY-SA des photos d'origine.

## Écartées
- Jeu Kaggle : 256 px, mélange de photos et d'illustrations.
- Images sans auteur ni licence vérifiables.
- Une fontaine du musée Rockefeller (Jérusalem), qui n'est pas du zellige marocain.
- Une photo trop petite (316x328 px) et une mosaïque de lieu inconnu.

## Limites
- Petit jeu (21 images) : la LoRA risque de surapprendre.
- Les photos 0019 (train), 0014 et 0015 (test) viennent toutes de la médersa Ben Youssef : le test est donc moins indépendant de l'entraînement.
- Surtout des motifs géométriques en gros plan, sans personnes ni scènes d'ensemble.
## Sources et licences

| Photo | Auteur | Licence | Groupe | Images | Page |
|---|---|---|---|---|---|
| Medina_of_Marrakesh_Medersa_Ben_Youssef_mosaique_detail.jpg | Elena Tatiana Chis | CC BY-SA 4.0 | test | 2 | [Commons](https://commons.wikimedia.org/wiki/File:Medina_of_Marrakesh_Medersa_Ben_Youssef_mosaique_detail.jpg) |
| نظرة_مقربة_للزليج_في_مدرسة_ابن_يوسف.jpeg | إيان | CC BY-SA 4.0 | test | 2 | [Commons](https://commons.wikimedia.org/wiki/File:%D9%86%D8%B8%D8%B1%D8%A9_%D9%85%D9%82%D8%B1%D8%A8%D8%A9_%D9%84%D9%84%D8%B2%D9%84%D9%8A%D8%AC_%D9%81%D9%8A_%D9%85%D8%AF%D8%B1%D8%B3%D8%A9_%D8%A7%D8%A8%D9%86_%D9%8A%D9%88%D8%B3%D9%81.jpeg) |
| Bou_Inania_Medersa2.jpg | Ophelia2 | CC BY-SA 3.0 | test | 1 | [Commons](https://commons.wikimedia.org/wiki/File:Bou_Inania_Medersa2.jpg) |
| محكمة_الباشا_20_52_01_947000.jpeg | إيان | CC BY-SA 4.0 | train | 2 | [Commons](https://commons.wikimedia.org/wiki/File:%D9%85%D8%AD%D9%83%D9%85%D8%A9_%D8%A7%D9%84%D8%A8%D8%A7%D8%B4%D8%A7_20_52_01_947000.jpeg) |
| Mosaïc_in_the_Ben_Youssef_Madrasa,_Morocco_(2).jpg | M0tty | CC BY-SA 3.0 | train | 3 | [Commons](https://commons.wikimedia.org/wiki/File:Mosa%C3%AFc_in_the_Ben_Youssef_Madrasa,_Morocco_%282%29.jpg) |
| Zellij_fountain_at_Dar_Khalifa.jpg | Secretum Mundi | CC BY-SA 4.0 | train | 3 | [Commons](https://commons.wikimedia.org/wiki/File:Zellij_fountain_at_Dar_Khalifa.jpg) |
| Moroccan_zellige_in_Fes.jpg | Orlysi | CC BY-SA 4.0 | train | 2 | [Commons](https://commons.wikimedia.org/wiki/File:Moroccan_zellige_in_Fes.jpg) |
| Zellige_dar_benkhadra.JPG | Ismael zniber | CC BY-SA 3.0 | train | 3 | [Commons](https://commons.wikimedia.org/wiki/File:Zellige_dar_benkhadra.JPG) |
| Zellige_de_Rabat.JPG | Ismael zniber | CC BY-SA 3.0 | train | 2 | [Commons](https://commons.wikimedia.org/wiki/File:Zellige_de_Rabat.JPG) |
| Zellige-Marrakesh-1.JPG | Maupie | CC BY-SA 3.0 | train | 1 | [Commons](https://commons.wikimedia.org/wiki/File:Zellige-Marrakesh-1.JPG) |
