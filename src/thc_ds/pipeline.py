from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Dict

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

@dataclass
class ColumnMap:
    due_date: str
    shortage_amount: Optional[str] = None
    unit_price: Optional[str] = None
    ordered_units: Optional[str] = None
    received_units: Optional[str] = None

class ShortageAnalyzer:
    def __init__(self, df: pd.DataFrame, cmap: ColumnMap):
        self.df = df.copy()
        self.cmap = cmap

    def _parse_dates_and_numbers(self):
        self.df['__due_date'] = pd.to_datetime(self.df[self.cmap.due_date], errors='coerce', dayfirst=True)
        for c in [self.cmap.unit_price, self.cmap.ordered_units, self.cmap.received_units, self.cmap.shortage_amount]:
            if c and c in self.df.columns:
                self.df[f'__num__{c}'] = pd.to_numeric(self.df[c], errors='coerce')

    def _compute_shortage_amount(self):
        if self.cmap.shortage_amount and self.cmap.shortage_amount in self.df.columns:
            self.df['shortage_amount'] = self.df[f'__num__{self.cmap.shortage_amount}']
        else:
            needed = [self.cmap.unit_price, self.cmap.ordered_units, self.cmap.received_units]
            if any(x is None for x in needed):
                raise ValueError("No shortage_amount column found and unit/price columns not provided.")
            up = self.df[f'__num__{self.cmap.unit_price}']
            ou = self.df[f'__num__{self.cmap.ordered_units}']
            ru = self.df[f'__num__{self.cmap.received_units}']
            qty_short = (ou - ru).clip(lower=0)
            self.df['shortage_amount'] = qty_short * up

        self.df = self.df.dropna(subset=['__due_date', 'shortage_amount'])

    def _flags_and_year(self):
        today = pd.Timestamp.today().normalize()
        cutoff = today - pd.Timedelta(days=90)
        self.df['is_aged'] = self.df['__due_date'] < cutoff
        self.df['due_year'] = self.df['__due_date'].dt.year

    def compute(self) -> Dict[str, pd.DataFrame]:
        self._parse_dates_and_numbers()
        self._compute_shortage_amount()
        self._flags_and_year()

        total_shortage = float(self.df['shortage_amount'].sum())
        by_year = (self.df.groupby('due_year', dropna=False)['shortage_amount']
                   .sum().reset_index().sort_values('due_year'))
        aged_by_year = (self.df[self.df['is_aged']]
                        .groupby('due_year', dropna=False)['shortage_amount']
                        .sum().reset_index().sort_values('due_year'))

        merged = by_year.merge(aged_by_year, on='due_year', how='left', suffixes=('', '_aged'))
        merged['shortage_amount_aged'] = merged['shortage_amount_aged'].fillna(0.0)
        merged['aged_share_pct'] = np.where(merged['shortage_amount'] > 0,
                                            100 * merged['shortage_amount_aged'] / merged['shortage_amount'],
                                            0.0)

        summary = pd.DataFrame({
            'Metric': ['Total Shortage ($)', 'Aged Cutoff (days)'],
            'Value': [round(total_shortage, 2), 90]
        })

        return {
            'summary': summary,
            'by_year': merged.rename(columns={
                'due_year': 'Year',
                'shortage_amount': 'Shortage ($)',
                'shortage_amount_aged': 'Aged Shortage ($)',
                'aged_share_pct': 'Aged Share (%)'
            }),
            'aged_by_year': aged_by_year.rename(columns={
                'due_year': 'Year',
                'shortage_amount': 'Aged Shortage ($)'
            }),
            'data': self.df.copy()
        }

    @staticmethod
    def _save_bar(df_plot: pd.DataFrame, x_col: str, y_col: str, title: str, ylabel: str, out_name: str):
        import matplotlib.pyplot as plt
        plt.figure()
        x = df_plot[x_col].astype(int).astype(str)
        y = df_plot[y_col].astype(float)
        plt.bar(x, y)
        plt.title(title)
        plt.xlabel('Year')
        plt.ylabel(ylabel)
        plt.tight_layout()
        plt.savefig(out_name, dpi=150)
        plt.close()

    def export(self, tables: Dict[str, pd.DataFrame], out_excel: Path):
        with pd.ExcelWriter(out_excel, engine='xlsxwriter') as xw:
            tables['summary'].to_excel(xw, sheet_name='SUMMARY', index=False)
            tables['by_year'].to_excel(xw, sheet_name='BY_YEAR', index=False)
            tables['aged_by_year'].to_excel(xw, sheet_name='AGED_BY_YEAR', index=False)

            cols = ['__due_date', 'due_year', 'is_aged', 'shortage_amount']
            present_cols = [c for c in cols if c in tables['data'].columns]
            tables['data'][present_cols].to_excel(xw, sheet_name='DATA_WITH_FLAGS', index=False)

            for sheet in ['SUMMARY', 'BY_YEAR', 'AGED_BY_YEAR', 'DATA_WITH_FLAGS']:
                worksheet = xw.sheets[sheet]
                df_sheet = {'SUMMARY': tables['summary'],
                            'BY_YEAR': tables['by_year'],
                            'AGED_BY_YEAR': tables['aged_by_year'],
                            'DATA_WITH_FLAGS': tables['data'][present_cols]}[sheet]
                for i, col in enumerate(df_sheet.columns):
                    col_width = min(50, max(12, int(df_sheet[col].astype(str).str.len().quantile(0.9)) + 2))
                    worksheet.set_column(i, i, col_width)
        out_dir = out_excel.parent
        base = out_excel.stem

        if not tables['by_year'].empty:
            self._save_bar(
                tables['by_year'], 'Year', 'Shortage ($)',
                'Shortages by Year', 'Shortage ($)', 
                str(out_dir / f"{base}_shortages_by_year.png")
            )
        if not tables['aged_by_year'].empty:
            self._save_bar(
                tables['aged_by_year'], 'Year', 'Aged Shortage ($)',
                'Aged Shortages by Year', 'Aged Shortage ($)',
                str(out_dir / f"{base}_aged_shortages_by_year.png")
            )
