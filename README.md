# Jirapat | Engineering Documentation

An English-language engineering notebook covering power electronics, embedded firmware, and digital control. The first project is a 12 V DC-DC boost converter.

## Build and preview

Use Python 3.12, preferably in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m mkdocs build --strict
python scripts/check_site.py
python -m mkdocs serve
```

Open [the local preview](http://127.0.0.1:8000/). Try searching for “inductor,” switching color schemes, and viewing the derivations page. MathJax loads from jsDelivr for equation rendering.

## GitHub Pages

In the repository's [Pages settings](https://github.com/dewjirapat110-dot/engineering-documentation/settings/pages), select **GitHub Actions** as the publishing source. The workflow builds and checks pull requests. Pushes to `main` deploy the built artifact. The workflow can also be run manually on `main`.

[Published site](https://dewjirapat110-dot.github.io/engineering-documentation/)
