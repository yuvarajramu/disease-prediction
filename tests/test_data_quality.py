import polars as pl
from src.data.validate_data import basic_quality_report

def test_basic_quality_report():
    df = pl.DataFrame({"age": [20, 30, 30], "glucose": [90, None, 110]})
    report = basic_quality_report(df)
    assert report["rows"] == 3
    assert report["columns"] == 2
