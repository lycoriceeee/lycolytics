"""Load every CSV in data/raw into DuckDB and print each table's schema.

Run from the repo root:  python analyses/acs-overrated/01_load_clean.py
"""
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
DB = ROOT / "valorant.duckdb"


def main() -> None:
    csvs = sorted(RAW.glob("*.csv"))
    if not csvs:
        raise SystemExit(f"No CSV files found in {RAW}. See data/README.md.")

    con = duckdb.connect(str(DB))
    for path in csvs:
        table = "raw_" + path.stem.lower().replace("-", "_").replace(" ", "_")
        con.execute(
            f"CREATE OR REPLACE TABLE {table} AS "
            f"SELECT * FROM read_csv_auto('{path.as_posix()}')"
        )
        rows = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        print(f"\n== {table}: {rows:,} rows ==")
        print(con.execute(f"DESCRIBE {table}").df().to_string(index=False))
    con.close()


if __name__ == "__main__":
    main()
