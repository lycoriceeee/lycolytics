# Is ACS overrated?

**Question:** Does ACS (average combat score) predict winning better than other player stats, or does something else predict wins better?

**Caveat to address in the writeup:** ACS is measured on the same map being predicted, and it partly reflects rounds the team already won. This is a comparison of how well different same-map stats explain wins, not a pre-match prediction.

**Method (draft):**
- Aggregate player stats to the team-map level (mean ACS, K/D, KAST, first bloods, and so on).
- Fit cross-validated models that predict a team's map win from one stat set at a time.
- Compare held-out performance (log loss, AUC) across stat sets.

**Run order:**
1. `01_load_clean.py` loads `data/raw/*.csv` into DuckDB and prints each table's schema.
2. `02_model.py` builds the team-map table and fits the models.
3. `03_export.py` writes small result files into `site/src/data/acs-overrated/` for the website.

**Status:** not started. First check that the dataset has per-player stats.
