"""Build the team-map table and compare stat sets for predicting wins.

TODO once the schema is known (see output of 01_load_clean.py):
  1. Aggregate player rows to one row per team per map.
  2. Define stat sets, for example {"acs": [...], "kd": [...], "kast": [...]}.
  3. Cross-validate a model per stat set (group folds by match) and compare
     held-out log loss and AUC.
"""
