import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DBT_DIR = ROOT / "transform"
DUCKDB_PATH = Path(
    os.environ.get("DUCKDB_PATH", ROOT / "data" / "warehouse.duckdb")
).resolve()

DUCKDB_PATH.parent.mkdir(parents=True, exist_ok=True)
os.environ["DUCKDB_PATH"] = str(DUCKDB_PATH)  # dbt
