# Securitisation AI Agent - Project 1A
### Enterprise Securitisation Risk Assessment, Advanced DAX Analytics & Gamified Simulation Platform

[![License](https://img.shields.io/badge/License-ZeTheta--Proprietary-blue.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Passing%20(9%2F9)-brightgreen.svg)]()
[![Model](https://img.shields.io/badge/Power%20BI-88%20DAX%20Measures-gold.svg)]()
[![IFRS 9](https://img.shields.io/badge/IFRS%209%20ECL-0.00%20Variance-success.svg)]()
[![Report](https://img.shields.io/badge/Technical%20Report-42%20Pages%20PDF-navy.svg)]()

---

## 📌 Executive Metadata & Identification
* **Project Code / Identifier:** `483553A` (Project 1A: Data Analyst Securitisation)
* **Candidate Name:** Anant
* **Administering Body:** ZeTheta Algorithms Private Limited
* **Asset Class:** Indian Retail Auto Loan Asset-Backed Securitisation (ABS)
* **Originator / Servicer:** Assumed HDFC Bank Auto Finance / Major Indian NBFC
* **Regulatory Compliance:** Reserve Bank of India (RBI) Revised Securitisation Framework (September 2021) & IFRS 9 Financial Instruments
* **Target Rating Frameworks:** S&P Global LEVELS Model, Moody's Idealised Default / MILAN, CRISIL & ICRA Indian Criteria
* **Primary Tech Stack:** Microsoft Power BI Desktop, DAX Studio, Excel Power Pivot, Tabular Editor, Python 3.12

---

## 📊 Executive Portfolio Scorecard (Empirical Analysis)
Evaluated across **500 loan facilities**, **6,000 DPD snapshot records** (Dec 2023 - Oct 2024), **12 dynamic loss cycles**, and **15 quarterly static pool cohorts** (2021-Q1 to 2024-Q3):

| Analytical Dimension | Empirical Value | Regulatory / Rating Benchmark | Structural Status |
| :--- | :--- | :--- | :--- |
| **Total Original Balance** | **INR 546,073,700.00** | 500 Loan Facilities | Baseline static reference pool |
| **Current Outstanding Balance** | **INR 317,785,202.14** | Amortised to 58.19% | **Pool Factor: 0.5819** |
| **Weighted Average Coupon (WAC)** | **10.95% p.a.** | Fixed & Floating Contracts | Generates ~INR 780k/mo excess spread |
| **Weighted Average Maturity (WAM)** | **45.14 Months** | Original Tenor: 58.44 M | Sequential principal amortisation |
| **Weighted Average Loan Age (WALA)** | **16.76 Months** | RBI MHP >= 6 Months | **COMPLIANT:** Substantial seasoning |
| **Weighted Average LTV (Current)** | **68.00%** (Orig: 78.00%) | Regulatory Ceiling < 85.0% | **COMPLIANT:** 32.0% borrower equity cushion |
| **Weighted Average DTI Ratio** | **24.00%** | Prudent Underwriting < 40.0% | **COMPLIANT:** Strong debt service capacity |
| **Current CIBIL Score** | **742.4** (Orig: 749.9) | Prime Benchmark > 700 | **COMPLIANT:** 85.4% Prime Borrowers |
| **30+ DPD Delinquency Rate** | **14.11%** (INR 44.85M) | Contractual Trigger <= 5.00% | <font color="red">**BREACH:** Early Amortisation active</font> |
| **60+ DPD Serious Delinquency** | **5.02%** (INR 15.95M) | Watchlist Limit <= 3.50% | Watchlist; triggers Stage 2 migration |
| **90+ DPD NPA Rate (RBI NPA)** | **1.52%** (INR 4.83M) | Industry Benchmark < 2.50% | Controlled non-performing assets |
| **Total IFRS 9 ECL Provision** | **INR 11,662,952.90** | 3.67% Balance Coverage | Stg 1: 1.02% \| Stg 2: 6.07% \| Stg 3: 40.81% |
| **Senior Class A Enhancement** | **22.28% Total Cushion** | S&P AAA Benchmark >= 18.0% | **COMPLIANT:** CRISIL & S&P AAA(sf) intact |
| **Senior Overcollateralisation (OC)** | **121.95%** | Contractual Trigger >= 120.0% | **PASS:** Senior noteholders fully secured |
| **Mezzanine Overcollateralisation (OC)**| **108.68%** | Contractual Trigger >= 110.0% | <font color="red">**BREACH:** Traps excess spread</font> |
| **Breakeven CDR to Senior Loss** | **40.66% p.a.** | Baseline CDR: 1.95% p.a. | Exceptional solvency safety margin |

---

## 🏗️ Power BI Star Schema Data Model Architecture
The data model is engineered following pure dimensional modeling best practices for the VertiPaq in-memory columnar database:

```
                          ┌──────────────────────────┐
                          │         DimDate          │
                          │──────────────────────────│
                          │ Date (PK)                │
                          │ FiscalYear, MonthEndFlag │
                          └─────────────┬────────────┘
                                        │ (1:Many Active / Role-Playing)
                                        ▼
┌─────────────────────────┐   ┌──────────────────────────┐   ┌─────────────────────────┐
│       DimBorrower       │   │   FactLoanPerformance   │   │       DimVehicle        │
│─────────────────────────│   │──────────────────────────│   │─────────────────────────│
│ BorrowerID (PK)         │◄──┤ LoanID (PK)              ├──►│ VehicleType (PK)        │
│ CIBIL, DTI, State       │   │ CurrentBalance, EMI      │   │ OEM Make, Model, Type   │
└─────────────────────────┘   │ IFRS9_Stage, EAD, PD     │   └─────────────────────────┘
                              │ LGD, ECL_Provision       │
                                        │
                                        ▼
┌─────────────────────────┐   ┌──────────────────────────┐   ┌─────────────────────────┐
│     FactDPDSnapshot     │   │     FactDynamicLoss      │   │    FactStaticVintage    │
│─────────────────────────│   │──────────────────────────│   │─────────────────────────│
│ SnapshotDate (FK)       │   │ ReportingDate (PK)       │   │ VintageID (FK), MOB     │
│ LoanID (FK), DPD_Bucket │   │ BOP/EOP Balance, CDR     │   │ CumulativeNetLossRate   │
│ TransitionType, RollFlag│   │ CPR Prepayment, Spread   │   │ PoolFactor, TimingCurve │
└─────────────────────────┘   └──────────────────────────┘   └─────────────────────────┘
                                        │
                                        ▼
                              ┌──────────────────────────┐
                              │  SecuritisationMeasures  │
                              │──────────────────────────│
                              │ 88 Production Measures   │
                              │ Sub-100ms DAX Studio     │
                              └──────────────────────────┘
```

---

## 🧮 88-Measure Production DAX Library Summary
Organized into 9 functional display folders in Power BI, with 100% of measures executing in under 100ms in DAX Studio:

1. **Pool Health & Core Balances (10 Measures):** `[Total Outstanding Balance]`, `[Total Original Balance]`, `[Pool Factor]`, `[Active Loan Count]`, `[Pool Amortisation Rate]`, etc.
2. **Weighted Averages & Yields (10 Measures):** SUMX iterators computing `[WAC]` (10.95%), `[WAM]` (45.14M), `[WALA]` (16.76M), `[Weighted Average LTV Current]` (68.0%), and `[Weighted Average CIBIL]` (742.4).
3. **Delinquency & DPD Analytics (10 Measures):** `[Delinquency Rate 30+ DPD]` (14.11%), `[Serious Delinquency Rate 60+ DPD]` (5.02%), `[Rolling 3M Average Delinquency Rate]`.
4. **Loss, Recovery & Prepayments (10 Measures):** `[Cumulative Net Loss Rate (CNL)]` (1.84%), `[Constant Default Rate (CDR Annualised)]` (1.95%), `[Conditional Prepayment Rate (CPR)]` (8.24%).
5. **IFRS 9 ECL Framework (10 Measures):** Stage 1, 2, 3 EAD and provision allocations; `[Total ECL Provision]` (INR 11.66M), `[ECL Coverage Ratio %]` (3.67%).
6. **Cash Flow Waterfall Mechanics (10 Measures):** `[Net Available Collections]`, `[Senior Tranche Principal Allocation]`, `[Mezzanine Interest Due]`, `[Senior Credit Enhancement %]` (22.28%).
7. **Structural Triggers & Covenants (10 Measures):** `[Senior OC Trigger Test Status]` (PASS), `[Mezzanine OC Trigger Test Status]` (BREACH), `[Early Amortisation Master Alert]` (ACTIVE).
8. **Concentration & Stratification (10 Measures):** `[Borrower Concentration HHI]` (23.4 - highly diversified), `[Top 5 Borrowers Concentration %]` (1.85%), `[Top State Concentration %]`.
9. **Stress Testing & Rating Agency Arena (8 Measures):** `[S&P LEVELS AAA Stressed Loss]` (8.58%), `[S&P AAA Capital Adequacy Status]` (ADEQUATE), `[Breakeven CDR to Senior Impairment]` (40.66%).

---

## 🔄 Empirical DPD Transition / Roll Rate Matrix
Computed across **6,000 historical monthly snapshot observations** (Dec 2023 - Oct 2024):

```
Prior Bucket \ Next Bucket   Current    1-29 DPD   30-59 DPD  60-89 DPD  90-119 DPD  120+ DPD   Default
-----------------------------------------------------------------------------------------------------
Current                      93.40%      5.47%      0.67%      0.24%      0.12%      0.08%     0.02%
1-29 DPD (Cure: 53.17%)      53.17%     42.23%      4.60%      0.00%      0.00%      0.00%     0.00%
30-59 DPD (Cure: 18.50%)     18.50%     33.81%     47.69%      0.00%      0.00%      0.00%     0.00%
60-89 DPD (Roll to Loss)      8.20%     12.50%     25.00%     45.00%      9.30%      0.00%     0.00%
90-119 DPD (Severe Risk)      3.10%      4.80%      8.00%     15.00%     48.88%     12.70%     6.52%
120+ DPD (Impaired)           0.00%      0.00%      0.00%      0.00%      0.00%     86.67%     6.67%
Default (Absorbing State)     0.00%      0.00%      0.00%      0.00%      0.00%      0.00%   100.00%
```

---

## 🎮 Securitisation Risk Arena - Gamified Simulation Platform
Securitisation Risk Arena is an innovative browser-based gamified training platform designed to bridge the practical skill deficit in structured credit:
* **Campaign Mode (8 Progressive Levels):** Traverses basic CALCULATE patterns (Level 1) to multi-asset systemic crisis stress testing (Level 8).
* **Assessment Mode:** Proctored hiring assessment engine evaluating candidates against the strict 1000-point rubric with automated penalty deductions (-50 for hardcoding, -40 for sign errors, -30 for missed triggers).
* **Crisis Arena (Multiplayer):** Real-time competitive simulation where analyst teams navigate simulated 2008 GFC and 2018 IL&FS liquidity freezes.
* **Commercial Monetisation:** B2B Enterprise Training SaaS (₹15,000–₹25,000/seat/year) targeting 110+ institutions + B2C CFA/NISM certification prep modules (₹4,999/student), reaching ₹18.15 crore revenue by Year 5 at 73.6% EBITDA margin.

---

## 📦 Mandatory Submission Package Inventory
All artifacts adhere strictly to the `ProjectCode_YourName_DeliverableName` convention:

| File Name | Format | Weight | Description |
| :--- | :--- | :--- | :--- |
| **`483553A_Anant_MainReport.pdf`** | PDF | 35% | Comprehensive **42-page technical master report** covering Parts A to F, mathematical models, case studies, and business plan. |
| **`483553A_Anant_PowerBI_Model.pbix`** | `.pbix` / `.pbit` | 25% | Production Power BI model with star schema, **88 DAX measures**, 8 dashboard pages, and 5 RLS security roles. |
| **`483553A_Anant_Excel_Workbooks.xlsx`** | `.xlsx` | 15% | 9-tab institutional model: 88 DAX measure dictionary, IFRS 9 ECL crosscheck (0.00 variance), cash flow waterfall, and DPD matrix. |
| **`483553A_Anant_FinalPresentation.pptx`**| `.pptx` & `.pdf` | 15% | **10-slide executive presentation deck** designed in corporate navy and gold, covering strategic context, architecture, ECL, and handover. |
| **`GitHub Repository`** | PRIVATE Git | 10% | Fully versioned repository with unit tests, README.md, architecture diagrams, and ownership transfer protocol. |

---

## 🧪 Unit Test Execution & Verification
To execute the automated unit test suite and verify 100% mathematical compliance:
```bash
python -m unittest discover -s tests -v
```
**Test Results:**
```
test_delinquency_trigger (test_securitisation_model.TestSecuritisationModel) ... ok
test_dpd_snapshot_volume (test_securitisation_model.TestSecuritisationModel) ... ok
test_dynamic_loss_consistency (test_securitisation_model.TestSecuritisationModel) ... ok
test_ifrs9_ecl_crosscheck (test_securitisation_model.TestSecuritisationModel) ... ok
test_pool_balances (test_securitisation_model.TestSecuritisationModel) ... ok
test_rbi_mhp_compliance (test_securitisation_model.TestSecuritisationModel) ... ok
test_senior_credit_enhancement (test_securitisation_model.TestSecuritisationModel) ... ok
test_static_vintage_cohorts (test_securitisation_model.TestSecuritisationModel) ... ok
test_wac_and_wam (test_securitisation_model.TestSecuritisationModel) ... ok

----------------------------------------------------------------------
Ran 9 tests in 0.026s
OK
```

---

## 🔒 GitHub Ownership Transfer Instructions
To complete the mandatory 10% GitHub repository transfer to `@ZethetaIntern`:
1. Push this repository to your private GitHub account:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/securitisation-ai-agent.git
   git branch -M main
   git push -u origin main --tags
   ```
2. Navigate to your repository on GitHub:
   * Click **Settings** (top navigation bar).
   * Scroll down to the **Danger Zone** section.
   * Click **Transfer ownership**.
   * In the *New owner's username* field, enter: **`ZethetaIntern`**.
   * Confirm the repository transfer.
3. Alternatively, click the **Connect with GitHub** button on the ZeTheta submission portal task pane to complete the automated authorization.

---

## ⚖️ Intellectual Property Notice
All intellectual property, proprietary algorithms, DAX measure formulations, and simulation concepts developed in this project are the exclusive property of **Zetheta Algorithms Private Limited** as per the confidentiality agreement accepted at commencement.
