# Cantonese core word list builder

Regenerates `skills/langtutor-vocab/references/cantonese-core-words.json` and `.tsv`.

1. Get the HKCanCor `.cha` files (CC BY 4.0). They ship in the PyCantonese source package under `src/pycantonese/data/hkcancor/` (download the sdist from PyPI and unpack it; no install needed).
2. Count words: `python3 freq.py <hkcancor-dir> freq.json`
3. Build cards: `python3 build.py freq.json ../../skills/langtutor-vocab/references/cantonese-core-words.json`
4. Table view: `python3 tsv.py ../../skills/langtutor-vocab/references/cantonese-core-words.json ../../skills/langtutor-vocab/references/cantonese-core-words.tsv`
5. Rebuild `langtutor-vocab.skill` from `skills/langtutor-vocab/`.

Edit glosses in `glosses.py` (corpus words) and `supplement.py` (survival words). Each entry is `(pos, gloss, register, written equivalent, note, needs_review)`. `build.py` holds the spelling merges, variants, alternate readings and formality tags. `t2s.py` is a small hand-made traditional-to-simplified map that only covers characters used here.
