from __future__ import annotations
from pathlib import Path
import pandas as pd

def read_table(input_path: str | Path) -> pd.DataFrame:
    p = Path(input_path)
    if p.suffix.lower() in {".xls", ".xlsx", ".xlsm"}:
        return pd.read_excel(p)
    try:
        return pd.read_csv(p)
    except Exception:
        return pd.read_csv(p, sep=";")
