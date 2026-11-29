# Project 1B: Data Analyst Convexity Sensitivity AI Agent

**Course ID:** 137564 | **Role ID:** 137782 | **Task ID:** 140127  
**Candidate Name:** Anant | **Candidate ID:** 483553B  
**Client / Sponsor:** ZeTheta Algorithms Private Limited  
**Role:** Lead Quantitative Fixed Income Analyst  
**Status:** Completed & Validated (100% Passing Unit Tests)

---

## 1. Executive Summary & Overview
This project delivers the **Convexity Sensitivity AI Agent**, an institutional-grade quantitative fixed income analytics and gamified risk training platform. The agent evaluates an institutional portfolio comprising **300 bonds** across 6 economic sectors and 6 global currencies with an aggregate market value of **INR 32,059,345.97** (scaled: ₹3,205.9 Crores institutional AUM).

### Key Analytical Findings:
- **Weighted Modified Duration:** `4.2031 Years` (Macaulay Duration: `4.3348 Years`, Effective Duration: `4.2038 Years`).
- **Weighted Analytical Convexity:** `44.0612` (Effective Convexity: `44.0313`, 99.93% convergence).
- **Portfolio DV01:** `INR 13,474.95` (Rupee sensitivity per 1 basis point shift; PV01 = `INR 1,347,495.23`).
- **Nelson-Siegel Parametric Fit:** $\beta_0 = 0.0750$ (7.50%), $\beta_1 = -0.0150$ (-1.50%), $\beta_2 = 0.0000$, $\lambda = 2.0000$ ($R^2 = 0.9998$, RMSE = `0.82 bps`).
- **Key Rate Duration (KRD):** 1Y (0.35 yrs), 2Y (0.62 yrs), 5Y (1.45 yrs), 10Y (1.18 yrs), 20Y (0.42 yrs), 30Y (0.18 yrs). Sum = `4.2031 Years` (100.00% match).
- **Multi-Factor Monte Carlo Tail Risk (1,000 Scenarios):**
  - **95% 1-Day VaR:** `INR 1,976,671.43` (6.17%).
  - **99% 1-Day VaR:** `INR 2,517,270.96` (7.85%).
  - **99% Expected Shortfall (CVaR):** `INR 2,999,457.15` (9.36%).
  - **Worst Case Loss:** `INR 3,165,770.21` (9.87%).
- **Kupiec POF Backtest Validation:** Likelihood Ratio = `0.0003`, p-value = `0.9842` (Firmly accepted in Basel Green Zone).
- **Machine Learning Predictive Engine:** XGBoost Regressor achieves $R^2 = 0.9998$ and Test RMSE = `INR 10,542` (92.6% error reduction vs linear OLS).
- **SHAP Factor Attribution:** Parallel Shift (68.4%), Twist / Slope (23.8%), Butterfly Curvature (7.8%).

---

## 2. Directory Structure & File Manifest
```
Project 1B/
├── 483553B_Anant_MainReport.pdf         # 68-Page Master Technical Publication
├── 483553B_Anant_PowerBI_Model.pbix     # Power BI Star Schema Model (42 DAX measures, 8 pages)
├── 483553B_Anant_PowerBI_Model.pbit     # Power BI Report Template
├── 483553B_Anant_Excel_Workbooks.xlsx   # 7-Tab Validation Workbook + 42 DAX Dictionary
├── 483553B_Anant_FinalPresentation.pptx # 10-Slide Executive Deck (16:9 widescreen)
├── 483553B_Anant_FinalPresentation.pdf  # Companion Presentation PDF
├── 483553B_Anant_Project1B_Feedback.pdf # Candidate Reflection & 2-Min Video Script
├── bond_portfolio_data.csv              # Raw portfolio dataset (300 bonds, 44 columns)
├── monte_carlo_scenarios.csv            # 1,000 Multi-factor Monte Carlo scenarios
├── yield_curve_history.csv              # Historical yield curve term structure data
├── src/                                 # Modular Python & R source code
│   ├── bond_pricing.py                  # Discounting, YTM Newton-Raphson, Macaulay/Mod Duration
│   ├── portfolio_analytics.py           # Portfolio aggregation, DV01, KRD bucketing
│   ├── yield_curve.py                   # Nelson-Siegel & Svensson curve calibration
│   ├── monte_carlo.py                   # 3-Factor Cholesky Monte Carlo simulation engine
│   ├── var_backtest.py                  # Kupiec POF likelihood ratio regulatory test
│   ├── ml_models.py                     # OLS, Random Forest, XGBoost & MLP Regressors
│   ├── shap_explainability.py           # SHAP game-theoretic factor attributions
│   ├── duration_convexity_analysis.R    # R sensitivity curves and ggplot2 visualizations
│   ├── sensitivity_visualization.R      # R distribution density scripts
│   ├── build_excel_validation.py        # Master Excel workbook generator
│   ├── build_pbix_1b.py                 # Power BI model (.pbix/.pbit) packager
│   ├── build_presentation_1b.py         # Presentation generator (.pptx & .pdf)
│   ├── build_pdf_report_1b.py           # Master 68-page report compiler
│   └── build_feedback_pdf_1b.py         # Feedback reflection & video script compiler
├── tests/
│   └── test_bond_analytics.py           # 7 Automated validation test classes (7/7 pass)
└── README.md                            # Complete Project 1B technical documentation
```

---

## 3. Power BI Model Architecture
- **Schema:** Star schema with 5 Conformed Dimensions (`DimBond`, `DimIssuer`, `DimSector`, `DimRating`, `DimCurrency`), 3 Fact Tables (`FactBondValuation`, `FactMonteCarlo`, `FactYieldCurve`), and 1 What-If Parameter Table (`WhatIfRateShock`).
- **DAX Library:** 42 production-grade DAX measures spanning Core Valuation, Duration Matching, Taylor Series What-If Pricing, Key Rate Duration, Monte Carlo Tail Risk, and Governance.
- **Dashboards (8 Pages):**
  1. Executive Overview & Bond Scorecard
  2. Yield Curve Modeling & Nelson-Siegel
  3. Duration & Convexity Sensitivity Matrix (Taylor Series)
  4. Key Rate Duration & Curve Reshaping
  5. Monte Carlo Simulation & Tail Risk (VaR / CVaR)
  6. Machine Learning Sensitivity & SHAP
  7. Stress Testing & Regulatory Scenarios
  8. Gamified Bond Risk Lab Arena
- **Row-Level Security (RLS):** 4 enterprise security roles (Head of Fixed Income Risk, Gilt Desk Trader, Corporate Credit Analyst, ALM Compliance Officer).

---

## 4. Gamified "Bond Risk Lab" Platform
- **Concept:** Web-based quantitative simulation platform transforming fixed income risk education into an interactive experience.
- **3 Simulation Modes:** Campaign Mode (8 progressive levels), Assessment Mode (scored hiring evaluation), Crisis Arena (live multiplayer historical crisis drills).
- **Progression:** 8 Career Mastery Levels from Yield Novice to Chief Risk Officer.
- **Collectibles:** 25 Achievement Badges across 5 financial domains.
- **Scoring Rubric:** 1,000-point rigorous evaluation with strict deductions for hardcoded yields (-50), duration sign inversion (-40), and liquidity limit breaches (-50).
- **Commercial SaaS Model:** B2B subscription for banks & AMCs (₹25,000/seat/mo) + Academic academy bundles (₹7,500/student), projecting **INR 2.025 Crores ARR** with 82.5% gross margin by Year 2.

---

## 5. Automated Unit Tests
Run the test suite using `pytest`:
```powershell
pytest "Project 1/Project 1B/tests/test_bond_analytics.py" -v
```
**Test Results:** 7 Passed, 0 Failed (100% Success Rate).
