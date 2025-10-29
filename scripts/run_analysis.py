from __future__ import annotations
import argparse
from pathlib import Path
import yaml
from thc_ds.io import read_table
from thc_ds.pipeline import ColumnMap, ShortageAnalyzer

def load_column_map(cfg_path: Path) -> ColumnMap:
    cfg = yaml.safe_load(Path(cfg_path).read_text(encoding="utf-8"))
    return ColumnMap(**cfg)

def main():
    parser = argparse.ArgumentParser(description="Shortages analysis CLI")
    parser.add_argument("--input", required=True, help="CSV/XLSX path")
    parser.add_argument("--out", default="report.xlsx", help="Output Excel filename (without path)")
    parser.add_argument("--config", default=str(Path(__file__).parents[1] / "config" / "columns.yaml"),
                        help="Path to columns.yaml")
    args = parser.parse_args()

    output_dir = Path(__file__).resolve().parents[1] / "output"
    output_dir.mkdir(exist_ok=True)

    df = read_table(args.input)
    cmap = load_column_map(args.config)

    analyzer = ShortageAnalyzer(df, cmap)
    tables = analyzer.compute()
    
    out_excel = output_dir / args.out
    analyzer.export(tables, out_excel)

    print(f"[OK] Wrote report to {out_excel.resolve()}")
    print("Sheets: SUMMARY, BY_YEAR, AGED_BY_YEAR, DATA_WITH_FLAGS")
    print("Charts: *_shortages_by_year.png, *_aged_shortages_by_year.png")

if __name__ == "__main__":
    main()
