# Faseeh model package

This directory contains the published Faseeh prototype package:

- `model.json`: package configuration and labels.
- `metadata.json`: bilingual metadata and dataset information.
- `weights.bin`: 32x32 grayscale class-prototype weights for the eight classes.

The page at `docs/index.html` loads these three files with CORS over GitHub Pages. This is Faseeh's compact offline prototype format; it is **not** an unmodified TensorFlow.js/Teachable Machine export. A native Teachable Machine export can replace these files later while keeping this directory and public URL.
