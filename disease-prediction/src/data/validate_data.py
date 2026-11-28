import polars as pl

def basic_quality_report(df: pl.DataFrame) -> dict:
    """Return basic shape, null counts, and duplicate-row count."""
    return {
        "rows": df.height,
        "columns": df.width,
        "null_counts": df.null_count().to_dicts()[0],
        "duplicate_rows": df.is_duplicated().sum(),
    }
