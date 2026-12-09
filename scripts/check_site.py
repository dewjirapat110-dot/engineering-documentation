"""Smoke-test the generated project pages, MathJax markup, and search index."""

import json
from pathlib import Path


SITE = Path(__file__).resolve().parents[1] / "site"
PROJECT_PAGES = (
    "requirements", "operating-principles", "derivations", "inductor",
    "capacitors", "mosfet", "diode", "simulation", "firmware",
    "digital-control", "hardware", "results", "experiments",
    "experiment-01", "experiment-02", "experiment-03", "experiment-04",
)


def page(relative_path):
    return (SITE / relative_path / "index.html").read_text(encoding="utf-8")


def require(check, message):
    if not check:
        raise SystemExit(message)


def main():
    home = page("")
    require("Jirapat | Engineering Documentation" in home, "Site title missing")
    for scheme in ("default", "slate"):
        require(f'data-md-color-scheme="{scheme}"' in home, f"Missing {scheme} palette")

    page("boost")
    for slug in PROJECT_PAGES:
        page(f"boost/{slug}")

    derivations = page("boost/derivations")
    require('class="arithmatex"' in derivations, "Math markup missing")
    require("mathjax@3.2.2/es5/tex-chtml.js" in derivations, "MathJax script missing")
    for slug in ("experiment-01", "experiment-02", "experiment-03", "experiment-04"):
        require('class="arithmatex"' in page(f"boost/{slug}"), f"Missing math markup for {slug}")
    require('class="highlight"' in page("boost/firmware"), "Code highlighting missing")

    index = json.loads((SITE / "search/search_index.json").read_text(encoding="utf-8"))
    locations = {entry["location"].split("#")[0] for entry in index["docs"]}
    for slug in PROJECT_PAGES:
        require(f"boost/{slug}/" in locations, f"Missing search entry for {slug}")

    print("Site smoke checks passed.")


if __name__ == "__main__":
    main()
