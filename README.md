# Git & GitHub Masterclass

Workshop materials for an interactive Git & GitHub session aimed at coding-club
members, from beginners to those with some experience.

## Contents

| File | What it is |
|---|---|
| `Git_GitHub_Masterclass.pptx` | The editable slide deck (65 slides) |
| `Git_GitHub_Masterclass.pdf` | PDF export of the deck |
| `WORKSHOP_GUIDE.md` | Teaching guide and slide-by-slide specification |
| `DEMO_COMMANDS.md` | Copy-ready commands for the live demos, with expected output |
| `REFERENCES.md` | Sources and asset attributions |
| `assets/` | Diagrams, mockups and logos used in the deck (catalogued in `assets/README.md`) |
| `build_deck.py` | Generates the `.pptx` from code |
| `generate_assets.py` | Generates the diagrams in `assets/` and downloads the official logos |

## Rebuilding

```bash
pip install python-pptx
python build_deck.py           # writes Git_GitHub_Masterclass.pptx (overwrites it)

pip install requests matplotlib pillow
python generate_assets.py      # regenerates assets/; needs internet for the logos
```

Run both scripts from the repository root because they use relative paths. The
PDF is an export of the deck; neither script produces it.

## Attribution

The Git logo is by Jason Long (CC BY 3.0). The GitHub mark belongs to GitHub.
See `REFERENCES.md` for every source.
