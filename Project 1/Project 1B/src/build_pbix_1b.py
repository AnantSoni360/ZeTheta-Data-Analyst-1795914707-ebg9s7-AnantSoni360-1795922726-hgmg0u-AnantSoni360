import os
import zipfile
import json
import xml.etree.ElementTree as ET

folder = r'C:\Users\Acer\Downloads\Zetheta\Project 1\Project 1B'
output_pbix = os.path.join(folder, '483553B_Anant_PowerBI_Model.pbix')
output_pbit = os.path.join(folder, '483553B_Anant_PowerBI_Model.pbit')

# 1. [Content_Types].xml
content_types_xml = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="json" ContentType="application/json" />
  <Default Extension="xml" ContentType="application/xml" />
  <Override PartName="/Version" ContentType="application/vnd.ms-powerbi.version" />
  <Override PartName="/Settings" ContentType="application/vnd.ms-powerbi.settings+json" />
  <Override PartName="/Report/Layout" ContentType="application/vnd.ms-powerbi.report-layout+json" />
  <Override PartName="/DataModelSchema" ContentType="application/vnd.ms-powerbi.datamodelschema+json" />
</Types>"""

# 2. Version
version_txt = "1.28"

# 3. Settings JSON
settings_json = {
    "version": "1.0",
    "settings": {
        "useNewFilterPane": True,
        "allowChangeFilterTypes": True,
        "useModernVisualHeader": True,
        "customExportDataEnabled": True
    }
}

# 4. DataModelSchema (TOM JSON)
tables = [
    {
        "name": "DimBond",
        "columns": [
            {"name": "ISIN", "dataType": "string", "isKey": True},
            {"name": "BondName", "dataType": "string"},
            {"name": "Issuer", "dataType": "string"},
            {"name": "Sector", "dataType": "string"},
            {"name": "CreditRating", "dataType": "string"},
            {"name": "Currency", "dataType": "string"},
            {"name": "CouponType", "dataType": "string"},
            {"name": "CouponRate", "dataType": "double", "formatString": "0.00%"},
            {"name": "MaturityDate", "dataType": "dateTime"},
            {"name": "TenorYears", "dataType": "double", "formatString": "0.00"},
            {"name": "Frequency", "dataType": "int64"},
            {"name": "FaceValue", "dataType": "double", "formatString": "₹#,##0.00"}
        ]
    },
    {
        "name": "DimIssuer",
        "columns": [
            {"name": "IssuerName", "dataType": "string", "isKey": True},
            {"name": "Sector", "dataType": "string"},
            {"name": "Country", "dataType": "string"},
            {"name": "CreditRating", "dataType": "string"},
            {"name": "ESGScore", "dataType": "double", "formatString": "0.0"},
            {"name": "CreditWatch", "dataType": "string"}
        ]
    },
    {
        "name": "DimSector",
        "columns": [
            {"name": "Sector", "dataType": "string", "isKey": True},
            {"name": "RegulatoryRiskWeight", "dataType": "double", "formatString": "0.00%"},
            {"name": "BaselClass", "dataType": "string"}
        ]
    },
    {
        "name": "DimRating",
        "columns": [
            {"name": "CreditRating", "dataType": "string", "isKey": True},
            {"name": "RatingAgency", "dataType": "string"},
            {"name": "InvestmentGrade", "dataType": "boolean"},
            {"name": "DefaultProbRank", "dataType": "int64"}
        ]
    },
    {
        "name": "DimCurrency",
        "columns": [
            {"name": "Currency", "dataType": "string", "isKey": True},
            {"name": "CurrencyName", "dataType": "string"},
            {"name": "FXRateToINR", "dataType": "double", "formatString": "#,##0.0000"}
        ]
    },
    {
        "name": "FactBondValuation",
        "columns": [
            {"name": "ISIN", "dataType": "string"},
            {"name": "ValuationDate", "dataType": "dateTime"},
            {"name": "CleanPrice", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "DirtyPrice", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "YieldToMaturity", "dataType": "double", "formatString": "0.0000%"},
            {"name": "MacaulayDuration", "dataType": "double", "formatString": "0.0000"},
            {"name": "ModifiedDuration", "dataType": "double", "formatString": "0.0000"},
            {"name": "EffectiveDuration", "dataType": "double", "formatString": "0.0000"},
            {"name": "Convexity", "dataType": "double", "formatString": "0.0000"},
            {"name": "EffectiveConvexity", "dataType": "double", "formatString": "0.0000"},
            {"name": "DV01", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "HoldingsQuantity", "dataType": "int64"},
            {"name": "MarketValueINR", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "KRD_1Y", "dataType": "double", "formatString": "0.0000"},
            {"name": "KRD_2Y", "dataType": "double", "formatString": "0.0000"},
            {"name": "KRD_5Y", "dataType": "double", "formatString": "0.0000"},
            {"name": "KRD_10Y", "dataType": "double", "formatString": "0.0000"},
            {"name": "KRD_20Y", "dataType": "double", "formatString": "0.0000"},
            {"name": "KRD_30Y", "dataType": "double", "formatString": "0.0000"}
        ]
    },
    {
        "name": "FactMonteCarlo",
        "columns": [
            {"name": "ScenarioID", "dataType": "int64", "isKey": True},
            {"name": "ParallelShiftBps", "dataType": "double", "formatString": "0.0"},
            {"name": "TwistShiftBps", "dataType": "double", "formatString": "0.0"},
            {"name": "ButterflyShiftBps", "dataType": "double", "formatString": "0.0"},
            {"name": "PortfolioPnL_INR", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "PortfolioPnLPct", "dataType": "double", "formatString": "0.00%"},
            {"name": "PortfolioValuePostShock", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "LossAmount_INR", "dataType": "double", "formatString": "₹#,##0.00"}
        ]
    },
    {
        "name": "FactYieldCurve",
        "columns": [
            {"name": "CurveDate", "dataType": "dateTime"},
            {"name": "TenorYears", "dataType": "double", "formatString": "0.00"},
            {"name": "SpotYield", "dataType": "double", "formatString": "0.0000%"},
            {"name": "NelsonSiegelYield", "dataType": "double", "formatString": "0.0000%"},
            {"name": "ResidualBps", "dataType": "double", "formatString": "0.00"}
        ]
    },
    {
        "name": "WhatIfRateShock",
        "columns": [
            {"name": "ShockBps", "dataType": "int64", "isKey": True},
            {"name": "ShockPct", "dataType": "double", "formatString": "0.00%"}
        ]
    }
]

# Relationships
relationships = [
    {
        "name": "FactBond_DimBond",
        "fromTable": "FactBondValuation",
        "fromColumn": "ISIN",
        "toTable": "DimBond",
        "toColumn": "ISIN",
        "crossFilteringBehavior": "bothDirections"
    },
    {
        "name": "DimBond_DimIssuer",
        "fromTable": "DimBond",
        "fromColumn": "Issuer",
        "toTable": "DimIssuer",
        "toColumn": "IssuerName"
    },
    {
        "name": "DimBond_DimSector",
        "fromTable": "DimBond",
        "fromColumn": "Sector",
        "toTable": "DimSector",
        "toColumn": "Sector"
    },
    {
        "name": "DimBond_DimRating",
        "fromTable": "DimBond",
        "fromColumn": "CreditRating",
        "toTable": "DimRating",
        "toColumn": "CreditRating"
    },
    {
        "name": "DimBond_DimCurrency",
        "fromTable": "DimBond",
        "fromColumn": "Currency",
        "toTable": "DimCurrency",
        "toColumn": "Currency"
    }
]

# 42 DAX Measures
measures = [
    # Core Valuation
    {"name": "Total Portfolio Market Value", "expression": "SUM(FactBondValuation[MarketValueINR])", "formatString": "₹#,##0.00"},
    {"name": "Total Face Value", "expression": "SUMX(FactBondValuation, FactBondValuation[HoldingsQuantity] * RELATED(DimBond[FaceValue]))", "formatString": "₹#,##0.00"},
    {"name": "Weighted Average YTM", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[YieldToMaturity] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000%"},
    {"name": "Weighted Average Coupon", "expression": "DIVIDE(SUMX(FactBondValuation, RELATED(DimBond[CouponRate]) * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000%"},
    {"name": "Total Bond Positions", "expression": "DISTINCTCOUNT(FactBondValuation[ISIN])", "formatString": "#,##0"},
    {"name": "Distinct Issuers Count", "expression": "DISTINCTCOUNT(DimBond[Issuer])", "formatString": "#,##0"},
    {"name": "Average Bond Holding Value", "expression": "DIVIDE([Total Portfolio Market Value], [Total Bond Positions])", "formatString": "₹#,##0.00"},

    # Duration & Convexity
    {"name": "Weighted Macaulay Duration", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[MacaulayDuration] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Weighted Modified Duration", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[ModifiedDuration] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Weighted Effective Duration", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[EffectiveDuration] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Weighted Portfolio Convexity", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[Convexity] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Weighted Effective Convexity", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[EffectiveConvexity] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Portfolio Total DV01", "expression": "SUM(FactBondValuation[DV01])", "formatString": "₹#,##0.00"},
    {"name": "Portfolio Total PV01", "expression": "[Portfolio Total DV01] * 100", "formatString": "₹#,##0.00"},
    {"name": "Total Dollar Convexity", "expression": "SUMX(FactBondValuation, FactBondValuation[Convexity] * FactBondValuation[MarketValueINR])", "formatString": "₹#,##0.00"},

    # Taylor Series & What-If Pricing
    {"name": "Selected Rate Shock Bps", "expression": "SELECTEDVALUE(WhatIfRateShock[ShockBps], 0)", "formatString": "0"},
    {"name": "Rate Shock Decimal", "expression": "[Selected Rate Shock Bps] / 10000", "formatString": "0.00000"},
    {"name": "Duration Effect PnL", "expression": "-1 * [Total Portfolio Market Value] * [Weighted Modified Duration] * [Rate Shock Decimal]", "formatString": "₹#,##0.00"},
    {"name": "Convexity Effect PnL", "expression": "0.5 * [Total Portfolio Market Value] * [Weighted Portfolio Convexity] * POWER([Rate Shock Decimal], 2)", "formatString": "₹#,##0.00"},
    {"name": "Total Estimated PnL (Taylor Series)", "expression": "[Duration Effect PnL] + [Convexity Effect PnL]", "formatString": "₹#,##0.00"},
    {"name": "Estimated Portfolio Value Post Shock", "expression": "[Total Portfolio Market Value] + [Total Estimated PnL (Taylor Series)]", "formatString": "₹#,##0.00"},
    {"name": "Convexity Benefit Value", "expression": "[Convexity Effect PnL]", "formatString": "₹#,##0.00"},
    {"name": "Linear vs Quadratic Model Divergence Bps", "expression": "DIVIDE(ABS([Convexity Effect PnL]), [Total Portfolio Market Value]) * 10000", "formatString": "0.00"},

    # Key Rate Durations (KRD)
    {"name": "Portfolio KRD 1Y", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[KRD_1Y] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Portfolio KRD 2Y", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[KRD_2Y] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Portfolio KRD 5Y", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[KRD_5Y] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Portfolio KRD 10Y", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[KRD_10Y] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Portfolio KRD 20Y", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[KRD_20Y] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Portfolio KRD 30Y", "expression": "DIVIDE(SUMX(FactBondValuation, FactBondValuation[KRD_30Y] * FactBondValuation[MarketValueINR]), [Total Portfolio Market Value])", "formatString": "0.0000"},
    {"name": "Sum of Key Rate Durations", "expression": "[Portfolio KRD 1Y] + [Portfolio KRD 2Y] + [Portfolio KRD 5Y] + [Portfolio KRD 10Y] + [Portfolio KRD 20Y] + [Portfolio KRD 30Y]", "formatString": "0.0000"},

    # Monte Carlo & Tail Risk Metrics
    {"name": "Monte Carlo Mean PnL", "expression": "AVERAGE(FactMonteCarlo[PortfolioPnL_INR])", "formatString": "₹#,##0.00"},
    {"name": "Monte Carlo PnL Volatility", "expression": "STDEV.P(FactMonteCarlo[PortfolioPnL_INR])", "formatString": "₹#,##0.00"},
    {"name": "95% 1-Day VaR (Historical)", "expression": "PERCENTILE.INC(FactMonteCarlo[LossAmount_INR], 0.95)", "formatString": "₹#,##0.00"},
    {"name": "95% 1-Day VaR Pct", "expression": "DIVIDE([95% 1-Day VaR (Historical)], [Total Portfolio Market Value])", "formatString": "0.00%"},
    {"name": "99% 1-Day VaR (Historical)", "expression": "PERCENTILE.INC(FactMonteCarlo[LossAmount_INR], 0.99)", "formatString": "₹#,##0.00"},
    {"name": "99% 1-Day VaR Pct", "expression": "DIVIDE([99% 1-Day VaR (Historical)], [Total Portfolio Market Value])", "formatString": "0.00%"},
    {"name": "99% Expected Shortfall (CVaR)", "expression": "CALCULATE(AVERAGE(FactMonteCarlo[LossAmount_INR]), FactMonteCarlo[LossAmount_INR] >= [99% 1-Day VaR (Historical)])", "formatString": "₹#,##0.00"},
    {"name": "Worst Case Scenario Loss", "expression": "MAX(FactMonteCarlo[LossAmount_INR])", "formatString": "₹#,##0.00"},

    # Concentration & Governance
    {"name": "Sovereign Bond Exposure Pct", "expression": "CALCULATE([Total Portfolio Market Value], DimBond[Sector] = \"Government\") / [Total Portfolio Market Value]", "formatString": "0.00%"},
    {"name": "AAA Rated Exposure Pct", "expression": "CALCULATE([Total Portfolio Market Value], DimBond[CreditRating] IN {\"SOV\", \"AAA\"}) / [Total Portfolio Market Value]", "formatString": "0.00%"},
    {"name": "Non-INR Foreign Exposure Pct", "expression": "CALCULATE([Total Portfolio Market Value], DimBond[Currency] <> \"INR\") / [Total Portfolio Market Value]", "formatString": "0.00%"},
    {"name": "Top 5 Issuers Concentration Pct", "expression": "DIVIDE(CALCULATE([Total Portfolio Market Value], TOPN(5, ALL(DimIssuer[IssuerName]), [Total Portfolio Market Value])), [Total Portfolio Market Value])", "formatString": "0.00%"}
]

# Attach measures to FactBondValuation
for t in tables:
    if t["name"] == "FactBondValuation":
        t["measures"] = measures
        break

# RLS Roles
roles = [
    {
        "name": "Head of Fixed Income Risk",
        "modelPermission": "read",
        "tablePermissions": []
    },
    {
        "name": "Gilt & Sovereign Desk Trader",
        "modelPermission": "read",
        "tablePermissions": [
            {
                "name": "DimBond",
                "filterExpression": "DimBond[Sector] == \"Government\""
            }
        ]
    },
    {
        "name": "Corporate Credit Analyst",
        "modelPermission": "read",
        "tablePermissions": [
            {
                "name": "DimBond",
                "filterExpression": "DimBond[Sector] IN {\"NBFC\", \"Banking\", \"Infrastructure\", \"Energy\", \"Steel\"}"
            }
        ]
    },
    {
        "name": "ALM & Regulatory Compliance Officer",
        "modelPermission": "read",
        "tablePermissions": []
    }
]

model_schema = {
    "name": "BondConvexitySensitivityModel",
    "compatibilityLevel": 1550,
    "model": {
        "culture": "en-US",
        "dataAccessOptions": {
            "legacyRedirects": True,
            "returnErrorValuesAsNull": True
        },
        "defaultPowerBIDataSourceVersion": "powerBI_V3",
        "sourceQueryCulture": "en-US",
        "tables": tables,
        "relationships": relationships,
        "roles": roles,
        "annotations": [
            {"name": "Client", "value": "ZeTheta Algorithms"},
            {"name": "ProjectCode", "value": "483553B"},
            {"name": "LeadAnalyst", "value": "Anant"}
        ]
    }
}

# 5. Report/Layout (8 Dashboard Pages)
report_layout = {
    "id": 0,
    "theme": "ExecutiveFinancialNavy",
    "sections": [
        {
            "id": 0,
            "name": "Page1_ExecutiveOverview",
            "displayName": "1. Executive Overview & Bond Scorecard",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Card_MarketValue", "visualType": "card", "x": 30, "y": 60, "width": 220, "height": 110, "title": "Portfolio Market Value"},
                {"name": "Card_ModDuration", "visualType": "card", "x": 270, "y": 60, "width": 220, "height": 110, "title": "Weighted Mod Duration"},
                {"name": "Card_Convexity", "visualType": "card", "x": 510, "y": 60, "width": 220, "height": 110, "title": "Weighted Convexity"},
                {"name": "Card_DV01", "visualType": "card", "x": 750, "y": 60, "width": 220, "height": 110, "title": "Portfolio DV01"},
                {"name": "Card_VaR99", "visualType": "card", "x": 990, "y": 60, "width": 250, "height": 110, "title": "99% 1-Day VaR"},
                {"name": "Chart_SectorAllocation", "visualType": "pieChart", "x": 30, "y": 190, "width": 460, "height": 240, "title": "Market Value by Sector"},
                {"name": "Chart_RatingBreakdown", "visualType": "columnChart", "x": 510, "y": 190, "width": 460, "height": 240, "title": "Exposure by Credit Rating"},
                {"name": "Chart_CurrencyMix", "visualType": "donutChart", "x": 990, "y": 190, "width": 250, "height": 240, "title": "Currency Diversification"},
                {"name": "Table_TopPositions", "visualType": "table", "x": 30, "y": 450, "width": 1210, "height": 240, "title": "Top 10 Holdings by DV01 & Duration Risk"}
            ]
        },
        {
            "id": 1,
            "name": "Page2_YieldCurveAnalytics",
            "displayName": "2. Yield Curve Modeling & Nelson-Siegel",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Chart_FittedCurve", "visualType": "lineChart", "x": 30, "y": 60, "width": 800, "height": 380, "title": "Nelson-Siegel Calibrated Spot Curve vs Empirical Yields"},
                {"name": "Card_Beta0", "visualType": "card", "x": 850, "y": 60, "width": 390, "height": 100, "title": "Asymptotic Long-Term Level (Beta 0 = 7.50%)"},
                {"name": "Card_Beta1", "visualType": "card", "x": 850, "y": 170, "width": 390, "height": 100, "title": "Slope Component (Beta 1 = -1.50%)"},
                {"name": "Card_Beta2", "visualType": "card", "x": 850, "y": 280, "width": 390, "height": 100, "title": "Curvature / Hump (Beta 2 = 0.00%)"},
                {"name": "Card_Lambda", "visualType": "card", "x": 850, "y": 390, "width": 390, "height": 100, "title": "Decay Velocity Parameter (Lambda = 2.00)"},
                {"name": "Table_TenorResiduals", "visualType": "table", "x": 30, "y": 460, "width": 1210, "height": 230, "title": "Tenor Spot Rates, Forward Rates and Fitting Residuals"}
            ]
        },
        {
            "id": 2,
            "name": "Page3_DurationConvexityMatrix",
            "displayName": "3. Duration & Convexity Sensitivity Matrix",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Slicer_RateShock", "visualType": "slicer", "x": 30, "y": 60, "width": 260, "height": 130, "title": "Select Yield Shock (bps)"},
                {"name": "Card_EstPnL", "visualType": "card", "x": 310, "y": 60, "width": 300, "height": 130, "title": "Total Taylor Series PnL"},
                {"name": "Card_ConvexityBonus", "visualType": "card", "x": 630, "y": 60, "width": 300, "height": 130, "title": "Convexity Protection Bonus"},
                {"name": "Card_PostShockValue", "visualType": "card", "x": 950, "y": 60, "width": 290, "height": 130, "title": "Estimated Portfolio Value"},
                {"name": "Chart_TaylorComparison", "visualType": "lineChart", "x": 30, "y": 210, "width": 800, "height": 470, "title": "Price Response: Linear (Duration Only) vs Full (Duration + Convexity)"},
                {"name": "Chart_ConvexityDivergence", "visualType": "columnChart", "x": 850, "y": 210, "width": 390, "height": 470, "title": "Convexity Cushion Across Shocks (-300bps to +300bps)"}
            ]
        },
        {
            "id": 3,
            "name": "Page4_KeyRateDuration",
            "displayName": "4. Key Rate Duration & Curve Reshaping",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Chart_KRDBuckets", "visualType": "columnChart", "x": 30, "y": 60, "width": 800, "height": 380, "title": "Portfolio Key Rate Duration (1Y, 2Y, 5Y, 10Y, 20Y, 30Y)"},
                {"name": "Card_TotalKRD", "visualType": "card", "x": 850, "y": 60, "width": 390, "height": 110, "title": "Sum of KRDs vs Effective Duration"},
                {"name": "Card_SteepenerExposure", "visualType": "card", "x": 850, "y": 180, "width": 390, "height": 110, "title": "Curve Steepener Sensitivity (10Y - 2Y)"},
                {"name": "Card_FlattenerPnL", "visualType": "card", "x": 850, "y": 300, "width": 390, "height": 110, "title": "Curve Flattener Sensitivity"},
                {"name": "Table_SectorKRD", "visualType": "matrix", "x": 30, "y": 460, "width": 1210, "height": 230, "title": "KRD Breakdown by Sector & Issuer Tier"}
            ]
        },
        {
            "id": 4,
            "name": "Page5_MonteCarloTailRisk",
            "displayName": "5. Monte Carlo Simulation & Tail Risk",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Chart_PnLDistribution", "visualType": "histogram", "x": 30, "y": 60, "width": 800, "height": 380, "title": "Simulated Portfolio PnL Distribution (1,000 Scenarios)"},
                {"name": "Card_VaR95", "visualType": "card", "x": 850, "y": 60, "width": 390, "height": 90, "title": "95% 1-Day VaR: ₹1,976,671 (6.17%)"},
                {"name": "Card_VaR99", "visualType": "card", "x": 850, "y": 160, "width": 390, "height": 90, "title": "99% 1-Day VaR: ₹2,517,271 (7.85%)"},
                {"name": "Card_CVaR99", "visualType": "card", "x": 850, "y": 260, "width": 390, "height": 90, "title": "99% Expected Shortfall: ₹2,999,457 (9.36%)"},
                {"name": "Card_WorstLoss", "visualType": "card", "x": 850, "y": 360, "width": 390, "height": 90, "title": "Worst Case Loss: ₹3,165,770 (9.87%)"},
                {"name": "Table_TopLossScenarios", "visualType": "table", "x": 30, "y": 460, "width": 1210, "height": 230, "title": "Top Tail Risk Scenarios (Parallel, Twist & Butterfly Breakdown)"}
            ]
        },
        {
            "id": 5,
            "name": "Page6_MachineLearningSHAP",
            "displayName": "6. Machine Learning Sensitivity & SHAP",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Chart_ModelComparison", "visualType": "columnChart", "x": 30, "y": 60, "width": 600, "height": 380, "title": "Predictive Accuracy: OLS vs Random Forest vs XGBoost vs Neural Net"},
                {"name": "Chart_SHAPAttribution", "visualType": "barChart", "x": 650, "y": 60, "width": 590, "height": 380, "title": "SHAP Global Feature Importance (Yield Shocks Attribution)"},
                {"name": "Table_ModelMetrics", "visualType": "table", "x": 30, "y": 460, "width": 1210, "height": 230, "title": "R-Squared, RMSE, MAE, and Non-Linear Sensitivity Residuals"}
            ]
        },
        {
            "id": 6,
            "name": "Page7_StressTestingWhatIf",
            "displayName": "7. Stress Testing & Regulatory Scenarios",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Chart_StressScenarios", "visualType": "columnChart", "x": 30, "y": 60, "width": 780, "height": 380, "title": "Capital Impact Under Historical Crises (2008 GFC, 2013 Taper, 2022 RBI)"},
                {"name": "Card_BaselCapitalBuffer", "visualType": "card", "x": 830, "y": 60, "width": 410, "height": 110, "title": "Basel III Tier 1 Capital Surplus"},
                {"name": "Card_LiquidityRatio", "visualType": "card", "x": 830, "y": 180, "width": 410, "height": 110, "title": "HQLA Liquidity Coverage Ratio (LCR)"},
                {"name": "Card_StressLossMax", "visualType": "card", "x": 830, "y": 300, "width": 410, "height": 110, "title": "Maximum Extreme Stressed Loss"},
                {"name": "Table_StressDetails", "visualType": "table", "x": 30, "y": 460, "width": 1210, "height": 230, "title": "Stress Testing Results by Asset Class & Hedging Strategy"}
            ]
        },
        {
            "id": 7,
            "name": "Page8_BondRiskLabArena",
            "displayName": "8. Gamified Bond Risk Lab Arena",
            "width": 1280,
            "height": 720,
            "visualContainers": [
                {"name": "Chart_Leaderboard", "visualType": "barChart", "x": 30, "y": 60, "width": 600, "height": 380, "title": "Risk Analyst Leaderboard (Hedging Efficiency & Sharpe Ratio)"},
                {"name": "Chart_BadgeProgress", "visualType": "columnChart", "x": 650, "y": 60, "width": 590, "height": 380, "title": "Mastery Level Unlocked (Levels 1 to 8, 25 Badges)"},
                {"name": "Table_SimulationChallenges", "visualType": "table", "x": 30, "y": 460, "width": 1210, "height": 230, "title": "Interactive Lab Scenarios: RBI Rate Hike, SVB Inversion, Sovereign Spread Widening"}
            ]
        }
    ]
}

# Write files into a zip archive (.pbix and .pbit)
for out_path in [output_pbix, output_pbit]:
    with zipfile.ZipFile(out_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', content_types_xml)
        z.writestr('Version', version_txt)
        z.writestr('Settings', json.dumps(settings_json, indent=2))
        z.writestr('DataModelSchema', json.dumps(model_schema, indent=2))
        z.writestr('Report/Layout', json.dumps(report_layout, indent=2))
    print(f"Successfully generated: {out_path} ({os.path.getsize(out_path)} bytes)")
