# ZeTheta Data Analyst - Repository
### Advanced Financial Analytics, Risk Assessment & AI Agent Solutions

[![License](https://img.shields.io/badge/License-ZeTheta--Proprietary-blue.svg)](LICENSE)
[![Candidate](https://img.shields.io/badge/Candidate-Anant-gold.svg)]()
[![Modules](https://img.shields.io/badge/Completed-Project%201A-brightgreen.svg)]()
[![Status](https://img.shields.io/badge/Submission-Ready-success.svg)]()

---

## 📌 Repository Overview
This repository contains the end-to-end coursework, models, reports, presentations, and technical code developed by **Anant** for the **ZeTheta Data Analyst Program administered by ZeTheta Algorithms Private Limited**.

---

## 🗂️ Project Directory Structure

```
ZeTheta-Data-Analyst/
│
├── Project 1/
│   ├── README.md
│   │
│   ├── Project 1A/                                # Data Analyst Securitisation AI Agent
│   │   ├── README.md                              # Comprehensive Module 1A Documentation
│   │   ├── 483553A_Anant_MainReport.pdf           # 42-Page Master Technical Report (35% Weight)
│   │   ├── 483553A_Anant_PowerBI_Model.pbix       # Power BI Model with Star Schema & 88 DAX Measures (25%)
│   │   ├── 483553A_Anant_PowerBI_Model.pbit       # Power BI Template Companion
│   │   ├── 483553A_Anant_Excel_Workbooks.xlsx     # Master 9-Tab Excel Validation Model (15%)
│   │   ├── 483553A_Anant_FinalPresentation.pptx   # 10-Slide Executive Presentation Deck (15%)
│   │   ├── 483553A_Anant_FinalPresentation.pdf    # PDF Slide Deck
│   │   │
│   │   ├── auto_loan_securitisation_data.csv      # 500-Loan Raw Collateral Tape (58 Fields)
│   │   ├── dpd_snapshot_history.csv               # 6,000 Longitudinal Monthly Snapshot Records
│   │   ├── dynamic_loss_monthly.csv               # 12-Month Performance Series (CPR, CDR, Spread)
│   │   ├── static_pool_vintage_data.csv           # 15 Quarterly Origination Cohorts (MOB 1-36)
│   │   ├── 483553A_Data_Analyst_Securitisation.pdf# Project Specification Guide
│   │   │
│   │   ├── src/                                   # Model & Report Generation Pipeline
│   │   │   ├── build_excel_workbook.py            # Generates Master Excel Validation Workbook
│   │   │   ├── build_pbix.py                      # Generates Star Schema Power BI Model Package
│   │   │   ├── build_pdf_report.py                # Compiles 42-Page Master Report
│   │   │   └── build_presentation.py              # Generates Executive Presentation
│   │   │
│   │   └── tests/                                 # Unit Test Suite
│   │       └── test_securitisation_model.py       # 9/9 Automated Tests (100% Pass Rate)
│   │
│   ├── Project 1B/                                # Convexity Sensitivity AI Agent (Upcoming)
│   ├── Project 1C/                                # Forex Trading Signal (Upcoming)
│   └── Project 1D/                                # Commodity Price Forecasting Agent (Upcoming)
│
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 Module Highlights: Project 1A (Securitisation AI Agent)
* **Asset Class:** Indian Retail Auto Loan Asset-Backed Securitisation (ABS).
* **Pool Balances:** Original INR 546.07M | Current INR 317.79M (**Pool Factor: 0.5819**).
* **Key Yield Metrics:** WAC: 10.95% p.a. | WAM: 45.14 Months | WALA: 16.76 Months (RBI MHP Compliant).
* **Credit Enhancements:** Senior Class A Cushion: **22.28%** (CRISIL / S&P AAA(sf) Rating Maintained).
* **IFRS 9 ECL Model:** Total provision of **INR 11.66M** (3.67% portfolio coverage) cross-validated with **0.00 variance** against Excel.
* **Cash Flow Waterfall:** Top-down sequential distribution with automated cash traps diverting excess spread upon Mezzanine OC trigger breach.
* **DAX Measure Library:** **88 production-grade measures** across 9 categories executing in under 100ms in DAX Studio.
* **Securitisation Risk Arena:** Comprehensive browser-based gamified simulation concept featuring Campaign Mode (8 levels), Assessment Mode, and Crisis Arena backed by a 5-year B2B/B2C SaaS commercial model.

---

## 🧪 Automated Testing
Run the automated test suite from the repository root:
```bash
python -m unittest discover -s "Project 1/Project 1A/tests" -v
```

---

## 🔒 Ownership & Copyright
Copyright (c) 2026 ZeTheta Algorithms Private Limited. All intellectual property arising from this work is reserved under confidential assessment terms.
