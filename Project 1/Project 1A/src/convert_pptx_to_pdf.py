import os
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

folder = r'C:\Users\Acer\Downloads\Zetheta\Project 1A'
output_pdf = os.path.join(folder, '483553A_Anant_FinalPresentation.pdf')

doc = SimpleDocTemplate(
    output_pdf,
    pagesize=landscape(letter),
    leftMargin=36,
    rightMargin=36,
    topMargin=30,
    bottomMargin=30
)

styles = getSampleStyleSheet()

# Colors
NAVY = colors.HexColor('#1B365D')
STEEL = colors.HexColor('#4A777A')
GOLD = colors.HexColor('#D4AF37')
DARK = colors.HexColor('#1E293B')
MUTED = colors.HexColor('#64748B')
LIGHT_BG = colors.HexColor('#F4F7FA')
PASS_GREEN = colors.HexColor('#155724')
FAIL_RED = colors.HexColor('#721C24')

title_style = ParagraphStyle(
    'SlideTitle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=18,
    leading=22,
    textColor=NAVY
)
subtitle_style = ParagraphStyle(
    'SlideSubtitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=9,
    leading=12,
    textColor=STEEL,
    spaceAfter=8
)
body_style = ParagraphStyle(
    'SlideBody',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9,
    leading=13,
    textColor=DARK
)
bold_body = ParagraphStyle(
    'SlideBoldBody',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=9.5,
    leading=13,
    textColor=NAVY
)

slides_content = [
    # Slide 1: Title
    {
        "cat": "PROJECT 1A: DATA ANALYST - SECURITISATION AI AGENT",
        "title": "SECURITISATION AI AGENT: EXECUTIVE PRESENTATION",
        "content": [
            ("Project Code", "Project 1A - 483553A_Data_Analyst_Securitisation"),
            ("Candidate Name", "Anant"),
            ("Institution", "ZeTheta Algorithms Private Limited"),
            ("Domain Scope", "Asset-Backed Securitisation (ABS), IFRS 9 ECL Models, Cash Flow Waterfalls, Advanced DAX"),
            ("Technology Stack", "Microsoft Power BI Desktop, DAX Studio, Excel Power Pivot, Tabular Editor, Python"),
            ("Regulatory Alignment", "RBI Revised Securitisation Framework (2021), IFRS 9 Financial Instruments, S&P LEVELS, Moody's MILAN")
        ],
        "type": "table_pair"
    },
    # Slide 2: Exec Summary
    {
        "cat": "MODULE 1 | STRATEGIC CONTEXT & REGULATORY ALIGNMENT",
        "title": "Executive Summary & Indian Securitisation Landscape",
        "bullets": [
            "<b>Indian Securitisation Ecosystem:</b> Annual market volumes exceed ₹1.8 lakh crore, anchored heavily by retail auto loans, affordable housing, and microfinance pools.",
            "<b>RBI Master Directions (2021):</b> Mandates 10% Minimum Retention Requirement (MRR) for unrated/equity tranches and 6-month Minimum Holding Period (MHP).",
            "<b>Underlying Pool Profile:</b> 500 auto loans, Total Original Balance INR 546.07M, Current Balance INR 317.79M (Pool Factor: 0.5819), WAC: 10.95%, WAM: 45.14 Months.",
            "<b>Credit Profile:</b> Weighted Average LTV 68.00%, Weighted Average DTI 24.00%, Current CIBIL 742.4 (85% Prime).",
            "<b>Core Objective:</b> End-to-end transformation of SAP/ERP raw loan tapes into rating agency-grade analytics and interactive risk dashboards."
        ]
    },
    # Slide 3: Data Architecture
    {
        "cat": "MODULE 2 | DATA MODELING, POWER BI ARCHITECTURE & RELATIONSHIPS",
        "title": "Enterprise Data Architecture & Star Schema Design",
        "bullets": [
            "<b>Star Schema Topology:</b> Formulated around a high-performance star schema comprising 5 Dimensions and 4 Fact Tables with 1:Many unidirectional relationships.",
            "<b>Core Dimensions:</b> DimLoan (Origination, Maturity, OEM, Loan Terms), DimBorrower (Income, DTI, CIBIL, Geography), DimDate (Fiscal Calendar, Month-End Logic), DimVehicle, DimTranche.",
            "<b>Fact Table Granularities:</b> FactLoanPerformance (Loan-grain snapshot), FactDPDSnapshot (6,000 monthly loan-month records), FactDynamicLoss (12 monthly portfolio records), FactStaticVintage (375 quarterly cohort records).",
            "<b>Role-Playing Date Handling:</b> Implemented active relationship to Reporting Date and inactive relationship to Origination Date via USERELATIONSHIP DAX.",
            "<b>DAX Measure Repository:</b> Centralized SecuritisationMeasures table encapsulating 88 production-grade measures organized into 9 logical folders."
        ]
    },
    # Slide 4: DAX Engineering
    {
        "cat": "MODULE 3 | FILTER CONTEXT, ITERATORS, VIRTUAL TABLES & PERFORMANCE",
        "title": "Advanced DAX Engineering & 88-Measure Production Library",
        "bullets": [
            "<b>Comprehensive Coverage:</b> 88 fully formulated measures across 9 functional categories: Pool Health (10), Yields & WAC (10), Delinquency (10), Losses & CDR (10), IFRS 9 ECL (10), Waterfall (10), Triggers (10), Stratification & HHI (10), and Stress Testing (8).",
            "<b>Iterator Mastery:</b> Extensive application of SUMX, AVERAGEX, and MAXX over loan facilities to compute dynamic weighted metrics (WAC: 10.95%, WAM: 45.14M).",
            "<b>Virtual Table Stratification:</b> Dynamic HHI concentration index across 500 obligors using SUMMARIZE, ADDCOLUMNS, and POWER formulations.",
            "<b>Context Transition:</b> CALCULATE inside SUMX to evaluate portfolio-level expected credit loss and tranche overcollateralisation.",
            "<b>Engine Performance:</b> 100% of measures optimized to execute in under 100ms in DAX Studio (<30ms median execution time)."
        ]
    },
    # Slide 5: IFRS 9 ECL
    {
        "cat": "MODULE 4 | PD, LGD, EAD TERM STRUCTURES & ACCOUNTING PROVISIONS",
        "title": "IFRS 9 Expected Credit Loss (ECL) Model & Staging Analysis",
        "bullets": [
            "<b>Stage 1 (Performing):</b> 422 loans (85.89% balance | INR 272.93M), 12-month PD 2.24%, LGD 45.21%, Provision: INR 2,792,098 (1.02% coverage).",
            "<b>Stage 2 (Underperforming - SICR):</b> 45 loans (8.54% balance | INR 27.15M), Lifetime PD 12.50%, LGD 48.50%, Provision: INR 1,648,395 (6.07% coverage).",
            "<b>Stage 3 (Credit Impaired / Default):</b> 33 loans (5.57% balance | INR 17.70M), Lifetime PD 100.00%, LGD 40.81%, Provision: INR 7,222,460 (40.81% coverage).",
            "<b>Total Balance Sheet ECL:</b> INR 11,662,952.90 across portfolio, providing 3.67% total reserve coverage.",
            "<b>Excel Crosscheck:</b> Verified 0.00 variance between Power BI DAX engine and Excel formula (EAD * PD * LGD) across all 500 individual loans."
        ]
    },
    # Slide 6: DPD Roll Rates
    {
        "cat": "MODULE 5 | DELINQUENCY MIGRATION, CURE RATES & EARLY WARNING SIGNALS",
        "title": "Days Past Due (DPD) Roll Rates & Transition Matrix",
        "bullets": [
            "<b>Empirical Transition Basis:</b> Derived from 6,000 historical monthly snapshot observations across 11 reporting dates (Dec 2023 to Oct 2024).",
            "<b>Early Bucket Cure Velocity:</b> 53.17% of 1-29 DPD loans cure back to Current status in the subsequent month, reflecting technical/operational bounce.",
            "<b>Deterioration Threshold:</b> Beyond 60 DPD, cure probability drops below 20%, while roll rate to 120+ DPD / Default accelerates past 50%.",
            "<b>Contractual Trigger Breach:</b> Current 30+ DPD delinquency stands at 6.45%, breaching the 5.00% contractual trigger and enforcing Early Amortisation covenants.",
            "<b>Regulatory SMA Mapping:</b> Fully integrated with RBI Special Mention Accounts: SMA-0 (1-29 DPD), SMA-1 (30-59 DPD), SMA-2 (60-89 DPD), and NPA (90+ DPD)."
        ]
    },
    # Slide 7: Vintage & Dynamic Loss
    {
        "cat": "MODULE 6 | LOSS TIMING CURVES, CPR PREPAYMENT SPEEDS & EXCESS SPREAD",
        "title": "Static Pool Vintage Curves & Dynamic Portfolio Run-Off",
        "bullets": [
            "<b>15 Quarterly Vintages Analyzed:</b> Comprehensive evaluation of cohorts from 2021-Q1 through 2024-Q3 up to 36 Months on Book (MOB).",
            "<b>Front-Loaded Loss Pattern:</b> Auto loan net losses accelerate from MOB 6, peak between MOB 14-20, and flatten after MOB 26.",
            "<b>Ultimate CNL Trajectory:</b> Mature 2021 cohorts finalize at 2.45% - 2.60% cumulative net loss rate, affirming strong underwriting quality.",
            "<b>Dynamic Performance:</b> Annualised Constant Default Rate (CDR) stabilizes between 1.65% and 2.38%; Prepayment speed (CPR) averages 8.24% p.a.",
            "<b>Excess Spread Cushion:</b> Monthly excess spread generation of ~INR 780,000 (~2.95% p.a. on collateral) acts as the first line of credit defense."
        ]
    },
    # Slide 8: Waterfall & Tranches
    {
        "cat": "MODULE 7 | PRIORITY OF PAYMENTS, OVERCOLLATERALISATION & TRIGGER BREACHES",
        "title": "Cash Flow Waterfall, Tranche Servicing & Structural Triggers",
        "bullets": [
            "<b>Capital Structure:</b> Class A Notes (82% | INR 260.58M | CRISIL AAA(sf)), Class B Notes (10% | INR 31.78M | CRISIL AA(sf)), Class C Equity (8% | INR 25.42M).",
            "<b>Sequential Priority of Payments:</b> Collections → Senior Fees (25 bps) → Senior Class A Interest (7.80%) → Senior Class A Principal → Class B Interest (9.50%) → Class B Principal → Reserve Fund → Equity Residual.",
            "<b>Reserve Account:</b> Fully funded at contractual target of INR 13,651,842.50 (2.50% of initial pool balance).",
            "<b>Senior OC Status (PASS):</b> Current Senior OC stands at 121.95% vs >= 120.00% trigger, maintaining full investment grade safety for Class A.",
            "<b>Mezzanine OC Status (BREACH):</b> Current Mezzanine OC stands at 108.68% vs >= 110.00% trigger, trapping excess spread and accelerating senior deleveraging."
        ]
    },
    # Slide 9: Stress Testing & Case Studies
    {
        "cat": "MODULE 8 | S&P LEVELS, MOODY'S MILAN, 2008 GFC & IL&FS LESSONS",
        "title": "Macro Stress Testing, Rating Agency Arena & Case Studies",
        "bullets": [
            "<b>Rating Agency Stress Multiples:</b> Under S&P LEVELS AAA stress (3.5x base CNL = 8.58%), Senior Class A Credit Enhancement (22.28%) remains robustly adequate (13.70% headroom remaining).",
            "<b>Class B Loss Allocation:</b> Class B notes face partial impairment of INR 4.25M under severe AAA stress, confirming expected credit-tranching loss absorption.",
            "<b>Breakeven CDR Solvency:</b> Senior Class A notes can withstand an annual Constant Default Rate of 40.7% before suffering first-dollar impairment.",
            "<b>2008 GFC Securitisation Meltdown:</b> Demonstrated catastrophic consequences of flawed correlation assumptions, originate-to-distribute conflicts, and lack of loan tape transparency.",
            "<b>2018 IL&FS Collapse:</b> Highlighted structural contagion risk, lack of true ring-fencing, and importance of dynamic liquidity triggers."
        ]
    },
    # Slide 10: Risk Arena & Handover
    {
        "cat": "MODULE 9 | GAMIFIED SIMULATION, RLS GOVERNANCE & HANDOVER PROTOCOL",
        "title": "Securitisation Risk Arena Platform & Enterprise Handover",
        "bullets": [
            "<b>Gamified Simulation Platform:</b> Browser-based simulation architecture featuring Campaign Mode (8 levels), Assessment Mode (hiring drills), and Crisis Arena.",
            "<b>1000-Point Rubric:</b> Rigorous scoring framework assessing DAX accuracy, structural design, and penalizing hard-coded formulas (-50 pts) and missed triggers (-30 pts).",
            "<b>Row-Level Security (RLS):</b> Implemented 5 enterprise roles (Portfolio Manager, Risk Analyst, Senior Management, Auditor, Servicer) with dynamic DAX predicates.",
            "<b>Mandatory Deliverables Package:</b> 100% completion of 40+ page Comprehensive Technical Report, Power BI Model (.pbix), Excel Workbooks (.xlsx), and Slide Deck.",
            "<b>GitHub Repository Transfer:</b> Private repository configured with complete source code, tests, documentation, and ready for immediate transfer to @ZethetaIntern."
        ]
    }
]

story = []

for idx, slide in enumerate(slides_content, start=1):
    story.append(Paragraph(slide['cat'], subtitle_style))
    story.append(Paragraph(slide['title'], title_style))
    story.append(Spacer(1, 14))
    
    if slide.get("type") == "table_pair":
        data = [[Paragraph(f"<b>{k}</b>", bold_body), Paragraph(v, body_style)] for k, v in slide['content']]
        t = Table(data, colWidths=[200, 480])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), LIGHT_BG),
            ('TEXTCOLOR', (0, 0), (-1, -1), DARK),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#D0D7DE')),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        story.append(t)
    else:
        for b in slide.get('bullets', []):
            story.append(Paragraph(b, body_style))
            story.append(Spacer(1, 8))
            
    story.append(Spacer(1, 20))
    story.append(Paragraph(f"<b>ZeTheta Algorithms | Securitisation AI Agent | Candidate: Anant (483553A) | Slide {idx} of 10</b>", ParagraphStyle('F', fontName='Helvetica', fontSize=8, textColor=MUTED, alignment=2)))
    
    if idx < len(slides_content):
        story.append(PageBreak())

doc.build(story)
print(f"Presentation PDF successfully generated: {output_pdf}")
