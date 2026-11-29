# ZeTheta Data Analyst - Master Repository
### Advanced Financial Engineering, Fixed Income Risk Analytics & AI Agent Solutions

[![License](https://img.shields.io/badge/License-ZeTheta--Proprietary-blue.svg)](LICENSE)
[![Candidate](https://img.shields.io/badge/Candidate-Anant-gold.svg)]()
[![Modules Completed](https://img.shields.io/badge/Completed-Project%201A%20%26%201B-brightgreen.svg)]()
[![Status](https://img.shields.io/badge/Submission-Ready-success.svg)]()

---

## 📌 Repository Overview
This repository contains the comprehensive coursework, mathematical models, production-grade reports, Power BI data models, Excel validation workbooks, executive presentation decks, and Python/R codebases developed by **Anant** for the **ZeTheta Data Analyst Program administered by ZeTheta Algorithms Private Limited**.

---

## 🗂️ Project Directory Structure

```
ZeTheta-Data-Analyst/
│
├── Project 1/
│   ├── README.md                                  # Overview of all Project 1 modules
│   │
│   ├── Project 1A/                                # Data Analyst Securitisation AI Agent (483553A)
│   │   ├── 483553A_Anant_MainReport.pdf           # 42-Page Master Technical Report (35% Weight)
│   │   ├── 483553A_Anant_PowerBI_Model.pbix       # Power BI Star Schema Model (88 DAX Measures)
│   │   ├── 483553A_Anant_PowerBI_Model.pbit       # Power BI Report Template
│   │   ├── 483553A_Anant_Excel_Workbooks.xlsx     # Master 9-Tab Excel Validation Model
│   │   ├── 483553A_Anant_FinalPresentation.pptx   # 10-Slide Executive Presentation Deck
│   │   ├── 483553A_Anant_FinalPresentation.pdf    # Companion Presentation PDF
│   │   ├── 483553A_Anant_Project1A_Feedback.pdf   # Candidate Reflection & 2-Min Video Script
│   │   ├── auto_loan_securitisation_data.csv      # Raw Collateral Tape (500 Loans, 58 Columns)
│   │   ├── dpd_snapshot_history.csv               # 6,000 Monthly Performance Snapshots
│   │   ├── dynamic_loss_monthly.csv               # 12-Month Performance Curves (CPR, CDR)
│   │   ├── static_pool_vintage_data.csv           # 15 Quarterly Origination Vintages
│   │   ├── src/                                   # Python pipeline & report generators
│   │   └── tests/                                 # 9 Automated validation unit tests (9/9 pass)
│   │
│   └── Project 1B/                                # Convexity Sensitivity AI Agent (483553B)
│       ├── 483553B_Anant_MainReport.pdf           # 68-Page Master Technical Publication
│       ├── 483553B_Anant_PowerBI_Model.pbix       # Power BI Star Schema Model (42 DAX Measures)
│       ├── 483553B_Anant_PowerBI_Model.pbit       # Power BI Report Template
│       ├── 483553B_Anant_Excel_Workbooks.xlsx     # 7-Tab Validation Workbook + 42 DAX Dictionary
│       ├── 483553B_Anant_FinalPresentation.pptx   # 10-Slide Executive Presentation Deck
│       ├── 483553B_Anant_FinalPresentation.pdf    # Companion Presentation PDF
│       ├── 483553B_Anant_Project1B_Feedback.pdf   # Candidate Reflection & 2-Min Video Script
│       ├── bond_portfolio_data.csv                # 300 Institutional Bonds Dataset (44 Columns)
│       ├── monte_carlo_scenarios.csv              # 1,000 Multi-Factor Monte Carlo Scenarios
│       ├── yield_curve_history.csv                # 264 Historical Yield Curve Observations
│       ├── src/                                   # Modular Python & R analytical pipeline
│       │   ├── bond_pricing.py                    # Dirty/Clean price, YTM Newton-Raphson, Duration
│       │   ├── portfolio_analytics.py             # Portfolio DV01 & Key Rate Duration Engine
│       │   ├── yield_curve.py                     # Nelson-Siegel & Svensson curve calibration
│       │   ├── monte_carlo.py                     # 3-Factor Cholesky Monte Carlo simulation engine
│       │   ├── var_backtest.py                    # Kupiec POF likelihood ratio regulatory test
│       │   ├── ml_models.py                       # OLS, Random Forest, XGBoost & MLP Regressors
│       │   ├── shap_explainability.py             # SHAP game-theoretic factor attributions
│       │   ├── duration_convexity_analysis.R      # R sensitivity curves and ggplot2 charts
│       │   └── sensitivity_visualization.R        # R distribution density scripts
│       └── tests/                                 # 7 Automated validation unit tests (7/7 pass)
│
└── README.md                                      # Root repository documentation
```

---

## 📊 Summary of Completed Modules

| Module | Project Code | Topic / Asset Class | Key Deliverables | Verification Status |
| :--- | :--- | :--- | :--- | :--- |
| **Project 1A** | `483553A` | Auto Loan Securitisation ABS, IFRS 9 ECL, Waterfall & Risk Arena | 42-page PDF, .pbix, .xlsx, .pptx, Feedback PDF | **100% Passed (9/9 Tests)** |
| **Project 1B** | `483553B` | Convexity Sensitivity AI Agent, Nelson-Siegel, Monte Carlo VaR, XGBoost | 68-page PDF, .pbix, .xlsx, .pptx, Feedback PDF | **100% Passed (7/7 Tests)** |

---

## 🚀 Execution & Verification Instructions
All analytical models and unit test suites can be validated via pytest:
```powershell
# Run Project 1A Tests (9 tests)
pytest "Project 1/Project 1A/tests/test_securitisation_model.py" -v

# Run Project 1B Tests (7 tests)
pytest "Project 1/Project 1B/tests/test_bond_analytics.py" -v
```

---
*Developed by Anant for ZeTheta Algorithms Private Limited. All rights reserved.*
