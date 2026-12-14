# Where’s My Ring? (WMR)

An advanced multilingual AI agent skill and deterministic visual investigation toolkit for locating lost finger rings in photographs and video.

**Research prototype, not a trained detector or a guarantee of recovery.**

## Get started

Read [SKILL.md](SKILL.md) to use the workflow with a compatible visual AI agent. For local inspection, install Python and run:

```sh
pip install -r requirements.txt
python scripts/inspect_ring.py photo.jpg outputs/search
python scripts/inspect_ring.py photo.jpg outputs/mark --mark 500 773 42
python -m unittest discover -s tests -v
```

The second command marks an example coordinate; replace it with a verified candidate. Inspection creates 48 overlapping crops at native, 2× and 4× scales, RGB/HSV channels, grayscale and bright/dark morphological views. No generative reconstruction or automatic detection is performed.

## Documentation

- [Color, optics and perception](docs/color-and-optics.md)
- [Ring taxonomy](docs/ring-taxonomy.md)
- [Environment and recovery guide](docs/field-guide.md)
- [Public case registry](docs/cases.md)
- [Blind evaluation protocol](docs/validation.md)
- [Dataset governance](datasets/README.md)
- [Multilingual cards](locales/) — English, Portuguese, Japanese, Simplified and Traditional Chinese, Spanish, Russian, French, German, Italian, Korean, Arabic and Hindi.

## Core principles

Search all surfaces, including the rear surface immediately behind a foreground edge. Never require a metallic reflection, complete circular outline, particular color or visible target. Verify on the original and distinguish likely, possible and absent/unidentifiable cases.

## Privacy and training

Keep original private images local. Public case links are research leads, not a licensed training dataset. Obtain consent before publishing photographs. The project provides reusable agent instructions and a path to supervised dataset development, not trained weights.

## Status

Experimental. Detection accuracy has not been measured on a frozen real-world benchmark. Multilingual cards have not undergone native expert review. Contributions with reproducible cases, consented data and negative examples are welcome.
