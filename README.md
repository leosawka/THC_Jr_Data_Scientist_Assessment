# THC Shortages Analysis Project

## Overview
This project analyzes financial shortages from invoice data to identify trends, high-impact periods, and concentration by payee and marketplace.  
It was built as part of a data analysis exercise using **Python**, **Pandas**, **Matplotlib**, and a custom processing pipeline in `src/thc_ds/pipeline.py`.

The main workflow is contained in the notebook:
`Notebooks/analysis_full.ipynb`

---

## Project Structure
```
thc_shortages_project/
│
├── dataset/
│ └── Headers.2025-03-18.na-us_R (2).csv # Input dataset
│
├── output/
│ ├── analysis_shortages_by_year_en.png # Yearly shortages bar chart
│ ├── analysis_aged_shortages_by_year_en.png # Aged shortages (90+ days)
│ ├── analysis_monthly_trend_en.png # Monthly shortage trend
│ └── report.xlsx # Exported summary report
│
├── src/
│ └── thc_ds/
│ ├── init.py
│ └── pipeline.py # Contains ColumnMap & ShortageAnalyzer classes
│
└── Notebooks/
└── analysis_full.ipynb # Main analysis notebook
```

---

## Requirements
Install dependencies using `pip` or `conda`.  
Recommended Python version: **3.11+**

```bash
pip install -r requirements.txt
```

If you’re running the notebook in VSCode or Jupyter and see an error like:
`Running cells with '.conda (Python 3.13.5)' requires the ipykernel package`

Install it manually:
`pip install ipykernel`

## How to Run
1. Open the project in VSCode or JupyterLab.
2. Navigate to:
`Notebooks/analysis_full.ipynb`
3. Run all cells (Ctrl + Shift + Enter).
4. Results will be generated automatically in the `/output` folder:
  * PNG Visualizations
  * `report.xlsx` summary file

---

## Generated Outputs
After executing the notebook, you’ll obtain:
| **File** | **Description** |
| :------- | :------- |
| `analysis_shortages_by_year_en.png` | Bar chart showing yearly shortage distribution |
| `analysis_aged_shortages_by_year_en.png` | 90+ days aged shortages visualization |
| `analysis_monthly_trend_en.png` | Monthly shortage evolution over time |
| `report.xlsx` | Excel file containing summary tables and KPIs |

---

## Key Insights

| **Metric** | **Result** |
| :------- | :------- |
| **Total Shortage (USD)** | $877,997.87 |
| **Years with highest impact** | 2024–2025 |
| **Main Payees** | ABCDE, GHIJK |
| **Most affected Marketplace** | US |
| **Aged cutoff (days)** | 90 |

---

## Conclusions

Between **2023–2025**, the company experienced its highest monetary shortages, with most of the impact in **2024–2025**.
Shortages were mainly linked to **Payees ABCDE and GHIJK**, concentrated in the **US** marketplace.

♦ Recommendations:
* Monitor shortages monthly.
* Review the top 5 suppliers regularly.
* Focus on high-volume marketplaces.
* Establish preventive controls and a service-level agreement (SLA) for resolving aged shortages.

---

## Tech Stack
* **Python 3.11+**
* **Pandas** – Data manipulation
* **Matplotlib** – Visualization
* **NumPy** – Numerical operations
* **Jupyter Notebook** – Interactive analysis
* **Custom Pipeline** (`src/thc_ds/pipeline.py`) – Column mapping and KPI computation

---

## Author
**Jairo Leonardo Olivera Sawka**
Córdoba, Argentina

---

## License

```
Copyright (c) 2025 Jairo Leonardo Olivera Sawka.  
All rights reserved.

This project was created exclusively for evaluation and demonstration purposes.

You are **not authorized** to:
- Use this code or its derivatives for personal, academic, or commercial purposes.  
- Modify, copy, share, publish, or redistribute any part of this repository.  
- Integrate or reference this work in other software, datasets, or materials.  

Any use, reproduction, or distribution without explicit written consent from the author is strictly prohibited.
```

---

## Disclaimer
This repository contains synthetic data and analysis scripts for internal demonstration only.
It does not represent any real company, financial operation, or confidential information.