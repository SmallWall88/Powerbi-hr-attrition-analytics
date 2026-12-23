# HR Employee Attrition Analytics — Power BI

**Bernardo Murillo · Mesa Community College · coursework recovered from Fall 2025 archives**

Reconcile employee-level attrition rather than mixing row counts and distinct employee counts. The original report uses 12 pages and the screenshots report 16.19%; the recovered CSV contains repeated IDs. The corrected rate uses unique employees with consistent attrition status. Historical descriptive analysis, not employee-level prediction or hiring guidance.

## Recomputed findings

The source has 1,480 rows and 1,470 unique employee IDs. Ten rows repeat IDs. There are 237 distinct employees with recorded attrition, yielding 16.12%, compared with the original screenshot rate of 16.19% (238 rows divided by 1,470 employees).

## Evidence

- [Recomputed summary](evidence/summary.json)

![Recomputed aggregate visualization](evidence/analysis.png)

- [Original workbook/report inventory](evidence/workbook-inventory.json)

The original source artifacts stay in the private semester backup. This repository contains an independently recomputed aggregate analysis, not a replacement Tableau/Power BI file. Desktop rendering, interactions, refresh and original calculations have not been retested. Review dataset and course permissions before making derived results public.

## Reproduce locally

Python 3.11+; run from this directory in PowerShell:

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_data.py "C:\path\to\Fall Semester 2025.zip"
python scripts/analyze.py
python scripts/verify.py
```

The preparation script extracts only named original artifacts from your private archive into ignored directories. Open recovered original workbook/report files in private/ using the appropriate Desktop application; repoint the data source to the recovered files if necessary. Do not commit packaged files without inspecting embedded data.

## Verification and provenance

The original academic work was Bernardo Murillo's. ChatGPT prepared a new independent Python analysis, aggregate figure, documentation and reproducibility check. Original notebooks and their outputs are excluded when they contain raw records or local paths. The checks compare the rerun with captured aggregate results; they do not prove that the original visuals or measures were correct. No code license selected.

The Python analysis and aggregate comparison were rerun successfully during packaging (Python 3.11+, pandas 2.2.3, Matplotlib 3.10.8).
