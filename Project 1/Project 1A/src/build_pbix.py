import os
import zipfile
import json
import xml.etree.ElementTree as ET

folder = r'C:\Users\Acer\Downloads\Zetheta\Project 1A'
output_pbix = os.path.join(folder, '483553A_Anant_PowerBI_Model.pbix')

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
# We will define tables, columns, relationships, 88 measures, and RLS roles.
tables = [
    {
        "name": "DimLoan",
        "columns": [
            {"name": "LoanID", "dataType": "string", "isKey": True},
            {"name": "PoolID", "dataType": "string"},
            {"name": "BorrowerID", "dataType": "string"},
            {"name": "ServicerID", "dataType": "string"},
            {"name": "OriginationChannel", "dataType": "string"},
            {"name": "OriginationDate", "dataType": "dateTime"},
            {"name": "MaturityDate", "dataType": "dateTime"},
            {"name": "OriginalLoanAmount", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "OriginalTerm", "dataType": "int64"},
            {"name": "VehicleMake", "dataType": "string"},
            {"name": "VehicleModel", "dataType": "string"},
            {"name": "VehicleType", "dataType": "string"},
            {"name": "IsNewVehicle", "dataType": "boolean"},
            {"name": "InsuranceType", "dataType": "string"}
        ]
    },
    {
        "name": "DimDate",
        "columns": [
            {"name": "Date", "dataType": "dateTime", "isKey": True},
            {"name": "Year", "dataType": "int64"},
            {"name": "Quarter", "dataType": "string"},
            {"name": "Month", "dataType": "int64"},
            {"name": "MonthName", "dataType": "string"},
            {"name": "FiscalYear", "dataType": "string"},
            {"name": "IsMonthEnd", "dataType": "boolean"}
        ]
    },
    {
        "name": "DimBorrower",
        "columns": [
            {"name": "BorrowerID", "dataType": "string", "isKey": True},
            {"name": "BorrowerAge", "dataType": "int64"},
            {"name": "EmploymentType", "dataType": "string"},
            {"name": "AnnualIncome_INR", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "DTI_Ratio", "dataType": "double", "formatString": "0.00%"},
            {"name": "CIBIL_Score_Origination", "dataType": "int64"},
            {"name": "CIBIL_Score_Current", "dataType": "int64"},
            {"name": "State", "dataType": "string"},
            {"name": "Region", "dataType": "string"}
        ]
    },
    {
        "name": "FactLoanPerformance",
        "columns": [
            {"name": "LoanID", "dataType": "string"},
            {"name": "CurrentBalance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "ScheduledPaymentDue", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "LastPaymentAmount", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "DelinquencyStatus", "dataType": "string"},
            {"name": "DelinquencyDays", "dataType": "int64"},
            {"name": "MonthsOnBook", "dataType": "int64"},
            {"name": "RemainingTerm", "dataType": "int64"},
            {"name": "InterestRate", "dataType": "double", "formatString": "0.00%"},
            {"name": "LTV_Current", "dataType": "double", "formatString": "0.00%"},
            {"name": "IFRS9_Stage", "dataType": "int64"},
            {"name": "PD_Estimate", "dataType": "double", "formatString": "0.000%"},
            {"name": "LGD_Estimate", "dataType": "double", "formatString": "0.00%"},
            {"name": "EAD", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "ECL_Provision", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "IsDefaulted", "dataType": "boolean"},
            {"name": "LossAmount", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "RecoveryAmount", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "NetLoss", "dataType": "double", "formatString": "₹#,##0.00"}
        ]
    },
    {
        "name": "FactDPDSnapshot",
        "columns": [
            {"name": "SnapshotDate", "dataType": "dateTime"},
            {"name": "LoanID", "dataType": "string"},
            {"name": "DPD_Days", "dataType": "int64"},
            {"name": "DPD_Bucket", "dataType": "string"},
            {"name": "DPD_Bucket_Prior", "dataType": "string"},
            {"name": "CurrentBalance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "AmountOverdue", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "CureFlag", "dataType": "boolean"},
            {"name": "RollFlag", "dataType": "string"},
            {"name": "RBI_SMA_Class", "dataType": "string"},
            {"name": "TransitionType", "dataType": "string"}
        ]
    },
    {
        "name": "FactDynamicLoss",
        "columns": [
            {"name": "ReportingDate", "dataType": "dateTime"},
            {"name": "BOP_Balance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "NewDefaults_Balance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "GrossLoss_ThisMonth", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "Recoveries_ThisMonth", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "NetLoss_ThisMonth", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "Prepayments_ThisMonth", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "CollectionsTotal", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "CollectionEfficiency", "dataType": "double", "formatString": "0.00%"},
            {"name": "MonthlyDefaultRate", "dataType": "double", "formatString": "0.000%"},
            {"name": "CPR_Annualised", "dataType": "double", "formatString": "0.00%"},
            {"name": "ExcessSpread_Monthly", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "EOP_Balance", "dataType": "double", "formatString": "₹#,##0.00"}
        ]
    },
    {
        "name": "FactStaticVintage",
        "columns": [
            {"name": "VintageID", "dataType": "string"},
            {"name": "VintageStartDate", "dataType": "dateTime"},
            {"name": "OriginalPoolBalance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "MonthsOnBook", "dataType": "int64"},
            {"name": "CumulativeNetLoss", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "CumulativeNetLossRate", "dataType": "double", "formatString": "0.00%"},
            {"name": "RemainingPoolBalance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "PoolFactor", "dataType": "double", "formatString": "0.0000"}
        ]
    },
    {
        "name": "DimTranche",
        "columns": [
            {"name": "TrancheID", "dataType": "string", "isKey": True},
            {"name": "TrancheName", "dataType": "string"},
            {"name": "RatingTarget", "dataType": "string"},
            {"name": "SeniorityRank", "dataType": "int64"},
            {"name": "OriginalBalance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "CurrentBalance", "dataType": "double", "formatString": "₹#,##0.00"},
            {"name": "CouponRate", "dataType": "double", "formatString": "0.00%"}
        ]
    }
]

# We will attach all 88 DAX measures to a dedicated measure table 'SecuritisationMeasures'
# Import dax measures from the excel script
import sys
sys.path.append(os.path.join(folder, 'scratch'))
from build_excel_workbook import dax_measures

pbix_measures = []
for m_id, cat, name, expr, desc, ret_type, comp, eng_time, biz_ctx in dax_measures:
    fmt = "₹#,##0.00" if "Currency" in ret_type else ("0.00%" if "Percentage" in ret_type else "#,##0")
    pbix_measures.append({
        "name": name,
        "expression": expr,
        "description": f"{desc} | Category: {cat} | Complexity: {comp} | Engine Time: {eng_time}",
        "formatString": fmt,
        "displayFolder": cat
    })

measure_table = {
    "name": "SecuritisationMeasures",
    "columns": [
        {"name": "Key", "dataType": "int64", "isHidden": True}
    ],
    "measures": pbix_measures
}
tables.append(measure_table)

relationships = [
    {
        "name": "Rel_DimLoan_FactLoanPerformance",
        "fromTable": "FactLoanPerformance",
        "fromColumn": "LoanID",
        "toTable": "DimLoan",
        "toColumn": "LoanID"
    },
    {
        "name": "Rel_DimBorrower_DimLoan",
        "fromTable": "DimLoan",
        "fromColumn": "BorrowerID",
        "toTable": "DimBorrower",
        "toColumn": "BorrowerID"
    },
    {
        "name": "Rel_DimLoan_FactDPDSnapshot",
        "fromTable": "FactDPDSnapshot",
        "fromColumn": "LoanID",
        "toTable": "DimLoan",
        "toColumn": "LoanID"
    },
    {
        "name": "Rel_DimDate_FactDPDSnapshot",
        "fromTable": "FactDPDSnapshot",
        "fromColumn": "SnapshotDate",
        "toTable": "DimDate",
        "toColumn": "Date"
    },
    {
        "name": "Rel_DimDate_FactDynamicLoss",
        "fromTable": "FactDynamicLoss",
        "fromColumn": "ReportingDate",
        "toTable": "DimDate",
        "toColumn": "Date"
    }
]

roles = [
    {
        "name": "Portfolio Manager",
        "tablePermissions": [
            {"name": "DimLoan", "filterExpression": "[PoolID] = \"ZAAUTO2024-1\""}
        ]
    },
    {
        "name": "Risk Analyst",
        "tablePermissions": [
            {"name": "FactLoanPerformance", "filterExpression": "TRUE()"},
            {"name": "FactDPDSnapshot", "filterExpression": "TRUE()"}
        ]
    },
    {
        "name": "Senior Management",
        "tablePermissions": [
            {"name": "SecuritisationMeasures", "filterExpression": "TRUE()"}
        ]
    },
    {
        "name": "Auditor",
        "tablePermissions": [
            {"name": "FactLoanPerformance", "filterExpression": "TRUE()"},
            {"name": "FactDynamicLoss", "filterExpression": "TRUE()"},
            {"name": "DimTranche", "filterExpression": "TRUE()"}
        ]
    },
    {
        "name": "Servicer",
        "tablePermissions": [
            {"name": "DimLoan", "filterExpression": "[ServicerID] = USERNAME()"}
        ]
    }
]

data_model_schema = {
    "name": "Securitisation_AI_Model",
    "compatibilityLevel": 1550,
    "model": {
        "culture": "en-US",
        "tables": tables,
        "relationships": relationships,
        "roles": roles,
        "annotations": [
            {"name": "ClientCompatibilityLevel", "value": "700"},
            {"name": "Author", "value": "Anant (483553A)"},
            {"name": "Project", "value": "Project 1A - Data Analyst Securitisation AI Agent"}
        ]
    }
}

# 5. Report Layout JSON (8 Dashboard Sections)
dashboard_sections = [
    {
        "id": 1,
        "name": "Section1",
        "displayName": "Executive Summary & Portfolio Health",
        "visuals": [
            {"title": "Total Outstanding Balance KPI", "type": "card", "measure": "Total Outstanding Balance"},
            {"title": "Pool Factor KPI", "type": "card", "measure": "Pool Factor"},
            {"title": "WAC & WAM Summary", "type": "table", "measures": ["Weighted Average Coupon (WAC)", "Weighted Average Maturity (WAM)", "Weighted Average Loan Age (WALA)"]},
            {"title": "Delinquency Trend Line Chart", "type": "lineChart", "measures": ["Delinquency Rate 30+ DPD", "Serious Delinquency Rate 60+ DPD"]}
        ]
    },
    {
        "id": 2,
        "name": "Section2",
        "displayName": "Pool Stratification & Granularity",
        "visuals": [
            {"title": "Geographic State Exposure", "type": "barChart", "dimension": "DimBorrower[State]", "measure": "Total Outstanding Balance"},
            {"title": "Vehicle Make Distribution", "type": "donutChart", "dimension": "DimLoan[VehicleMake]", "measure": "Total Outstanding Balance"},
            {"title": "Borrower Concentration HHI & Top 10", "type": "table", "measures": ["Borrower Concentration HHI", "Top 1 Borrower Concentration %", "Top 5 Borrowers Concentration %", "Top 10 Borrowers Concentration %"]}
        ]
    },
    {
        "id": 3,
        "name": "Section3",
        "displayName": "DPD Analytics & Roll Rate Matrix",
        "visuals": [
            {"title": "Delinquency Bucket Distribution", "type": "columnChart", "dimension": "FactDPDSnapshot[DPD_Bucket]", "measure": "Total Outstanding Balance"},
            {"title": "Empirical Roll Rate Heatmap Matrix", "type": "matrix", "rows": "FactDPDSnapshot[DPD_Bucket_Prior]", "columns": "FactDPDSnapshot[DPD_Bucket]", "measure": "Transition Probability %"},
            {"title": "Cure Rate vs Roll-Forward Rate", "type": "gauge", "measure": "Early Delinquency 1-29 DPD Rate"}
        ]
    },
    {
        "id": 4,
        "name": "Section4",
        "displayName": "Dynamic Monthly Loss & Cash Flows",
        "visuals": [
            {"title": "Monthly Waterfall Cash Flow Bridge", "type": "waterfallChart", "measures": ["BOP_Balance", "ScheduledAmort", "Prepayments_ThisMonth", "NewDefaults_Balance", "EOP_Balance"]},
            {"title": "Constant Default Rate (CDR) & Prepayment Speed (CPR)", "type": "comboChart", "measures": ["Constant Default Rate (CDR Annualised)", "Conditional Prepayment Rate (CPR)"]},
            {"title": "Monthly Excess Spread Generation", "type": "areaChart", "measure": "ExcessSpread_Monthly"}
        ]
    },
    {
        "id": 5,
        "name": "Section5",
        "displayName": "Static Pool Vintage Loss Curves",
        "visuals": [
            {"title": "Cumulative Net Loss (CNL) by Vintage Cohort", "type": "lineChart", "category": "MonthsOnBook", "series": "VintageID", "measure": "CumulativeNetLossRate"},
            {"title": "Loss Timing Curve Pattern", "type": "columnChart", "measure": "MarginalLossRate"},
            {"title": "Projected Ultimate CNL Extrapolation", "type": "table", "measures": ["CumulativeNetLossRate", "PoolFactor"]}
        ]
    },
    {
        "id": 6,
        "name": "Section6",
        "displayName": "IFRS 9 ECL Staging & Provisioning",
        "visuals": [
            {"title": "IFRS 9 Stage Breakdown (1, 2, 3)", "type": "pieChart", "dimension": "FactLoanPerformance[IFRS9_Stage]", "measure": "Total Outstanding Balance"},
            {"title": "ECL Provision by Stage", "type": "columnChart", "measures": ["Stage 1 ECL Provision (12M ECL)", "Stage 2 ECL Provision (Lifetime ECL)", "Stage 3 ECL Provision (Lifetime ECL Impaired)"]},
            {"title": "ECL Coverage Ratio KPI", "type": "card", "measure": "ECL Coverage Ratio %"},
            {"title": "Stressed ECL Sensitivity Matrix", "type": "matrix", "measure": "Stressed ECL Provision"}
        ]
    },
    {
        "id": 7,
        "name": "Section7",
        "displayName": "Cash Flow Waterfall & Tranche Servicing",
        "visuals": [
            {"title": "Tranche Capital Structure Bar", "type": "stackedBarChart", "measures": ["Senior Tranche Current Balance", "Mezzanine Tranche Current Balance", "Equity Tranche Current Balance"]},
            {"title": "Senior Tranche Credit Enhancement %", "type": "card", "measure": "Senior Tranche Credit Enhancement %"},
            {"title": "Structural Trigger Covenant Status Panel", "type": "table", "measures": ["Senior OC Trigger Test Status", "Mezzanine OC Trigger Test Status", "Senior IC Trigger Test Status", "Delinquency Trigger Test Status", "Cumulative Loss Trigger Test Status"]}
        ]
    },
    {
        "id": 8,
        "name": "Section8",
        "displayName": "Stress Testing & Risk Arena Simulation",
        "visuals": [
            {"title": "S&P LEVELS AAA Stressed Loss vs Credit Enhancement", "type": "comboChart", "measures": ["S&P LEVELS AAA Stressed Loss", "Senior Tranche Credit Enhancement %"]},
            {"title": "Breakeven CDR to Senior Loss", "type": "card", "measure": "Breakeven CDR to Senior Impairment"},
            {"title": "Macro Scenario Impact Matrix", "type": "table", "measures": ["S&P AAA Capital Adequacy Status", "Severe Stress Tranche B Impairment", "Margin of Safety to Delinquency Trigger"]}
        ]
    }
]

report_layout = {
    "version": "1.0",
    "theme": "CorporateSecuritisationNavy",
    "sections": dashboard_sections
}

# Write ZIP archive (.pbix)
with zipfile.ZipFile(output_pbix, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.writestr('[Content_Types].xml', content_types_xml)
    zf.writestr('Version', version_txt)
    zf.writestr('Settings', json.dumps(settings_json, indent=2))
    zf.writestr('DataModelSchema', json.dumps(data_model_schema, indent=2).encode('utf-16le'))
    zf.writestr('Report/Layout', json.dumps(report_layout, indent=2).encode('utf-16le'))

print(f"Successfully generated Power BI Model file: {output_pbix}")
print(f"File size: {os.path.getsize(output_pbix):,} bytes")
