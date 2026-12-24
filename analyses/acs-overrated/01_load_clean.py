"""Load every CSV under data/raw (including subfolders) into DuckDB and print
each table's schema.

Run from the repo root:  python analyses/acs-overrated/01_load_clean.py
"""
import re
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
DB = ROOT / "valorant.duckdb"


def table_name(path: Path) -> str:
    """Build a table name from the CSV's path relative to RAW, so files with
    the same name in different folders (e.g. vct_2021/agents/maps_stats.csv
    and vct_2022/agents/maps_stats.csv) get different tables."""
    rel = path.relative_to(RAW).with_suffix("")
    return "raw_" + re.sub(r"[^a-z0-9]+", "_", rel.as_posix().lower()).strip("_")


def main() -> None:
    csvs = sorted(RAW.rglob("*.csv"))
    if not csvs:
        raise SystemExit(f"No CSV files found in {RAW}. See data/README.md.")

    con = duckdb.connect(str(DB))
    for path in csvs:
        table = table_name(path)
        con.execute(
            f"CREATE OR REPLACE TABLE {table} AS "
            f"SELECT * FROM read_csv_auto('{path.as_posix()}', quote='\"')"
        )
        result = con.execute(f"SELECT count(*) FROM {table}").fetchone()
        rows = result[0] if result else 0
        print(f"\n== {table}: {rows:,} rows ==")
        print(con.execute(f"DESCRIBE {table}").df().to_string(index=False))
    con.close()


if __name__ == "__main__":
    main()
