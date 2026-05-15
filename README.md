# Persona Network Graph (PyVis) [![Vercel Deploy](https://img.shields.io/github/deployments/alexhan28/social_profile/production?label=vercel&logo=vercel)](https://github.com/alexhan28/social_profile/deployments)

This project provides a **graph generator** for "人物图谱 + 社会关系" using PyVis.

## What this scaffold includes

- A comprehensive persona data template aligned with your field table
- A placeholder network dataset with around 10 profiles
- A graph generator that:
  - builds person nodes and relationship edges
  - attaches persona attributes to node/edge metadata (shown in hover)
  - exports an interactive HTML visualization

## Quick start

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Generate the graph:

```bash
python generate_graph.py
```

3. Open output:

- `output/persona_network.html`

## Data files

- `data/network_seed.json`: network with placeholder profiles and links
- `src/schema.py`: canonical template fields and helper factory

## Notes

- The current dataset intentionally uses placeholders only.
- You can edit `data/network_seed.json` later to fill real profile data.

## Environment requirements

- Python: `>=3.10` (tested on `3.13`)
- Dependencies: see `requirements.txt`

## Safe publishing checklist (GitHub)

- Do not commit virtual environments (`.venv/`) or local config files (`.env*`).
- Do not commit generated visualization outputs unless explicitly needed (`output/*.html` ignored).
- Keep only synthetic/test data in `data/network_seed.json`.
- Verify `git status` before push and confirm no private files are staged.

## Standard publish flow

```bash
git init
git add .
git commit -m "Initial commit: persona network graph scaffold"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```
