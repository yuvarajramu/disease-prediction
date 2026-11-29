from pathlib import Path
import polars as pl

def load_csv(path: str | Path) -> pl.DataFrame:
    """Load a CSV dataset. Add schema and provenance checks before training."""
    return pl.read_csv(path, try_parse_dates=True)
