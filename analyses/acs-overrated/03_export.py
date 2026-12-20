"""Write small result files for the website.

Outputs go to site/src/data/acs-overrated/ (JSON or CSV only, no raw data).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "site" / "src" / "data" / "acs-overrated"
OUT.mkdir(parents=True, exist_ok=True)

# TODO: load model results from 02_model.py and write e.g. results.json
