with open(r'C:\Users\Acer\Downloads\Zetheta\Project 1A\scratch\build_pdf_report.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Part B expansion: 8 Campaign Levels Table & 25 Achievement Badges Table
part_b_expansion = '''
story.append(Paragraph("B2.1 Detailed Campaign Mode Progression Matrix (Levels 1 to 8)", h2_style))
story.append(Paragraph(
    "The table below outlines the progressive technical curriculum, underlying asset class datasets, "
    "core DAX patterns introduced, and passing criteria across all 8 campaign levels:",
    body_style
))

levels_data = [
    [Paragraph("<b>Level</b>", table_header), Paragraph("<b>Level Title & Asset Class</b>", table_header), Paragraph("<b>Core DAX Patterns Introduced</b>", table_header), Paragraph("<b>Operational Scenario & Mission Brief</b>", table_header), Paragraph("<b>Passing Criteria</b>", table_header)],
    [Paragraph("<b>1</b>", table_text), Paragraph("<b>Data Foundation</b><br/>Auto Loan ABS", table_text), Paragraph("CALCULATE, SUM, COUNTROWS, filter context fundamentals", table_text), Paragraph("Single auto loan pool; baseline pool size, original balance, active loan counts, and basic delinquency splits.", table_text), Paragraph("100% measure accuracy; <20ms execution latency", table_text)],
    [Paragraph("<b>2</b>", table_text), Paragraph("<b>Time Intelligence</b><br/>Auto Loan ABS", table_text), Paragraph("DATESINPERIOD, PREVIOUSMONTH, YTD/MTD, rolling averages", table_text), Paragraph("12 months of snapshot history; build rolling 3M delinquency average and period-over-period variance metrics.", table_text), Paragraph("Accurate time shift; zero date filter corruption", table_text)],
    [Paragraph("<b>3</b>", table_text), Paragraph("<b>Iterator Mastery</b><br/>Auto ABS + RMBS", table_text), Paragraph("SUMX, AVERAGEX, MAXX, row context evaluation", table_text), Paragraph("Two distinct pools; compute balance-weighted metrics (WAC, WAM, WALA, Weighted LTV) across multiple tranches.", table_text), Paragraph("Correct row context handling; zero hardcoded weights", table_text)],
    [Paragraph("<b>4</b>", table_text), Paragraph("<b>Virtual Tables</b><br/>CLO / Corporate Loans", table_text), Paragraph("SUMMARIZE, ADDCOLUMNS, TOPN, RANKX, context transition", table_text), Paragraph("Stratify leveraged loans by industry, rating tier, and obligor; compute Herfindahl-Hirschman Index (HHI) concentration.", table_text), Paragraph("HHI correctly indexed; Top 10 exposure identified", table_text)],
    [Paragraph("<b>5</b>", table_text), Paragraph("<b>Waterfall Wizard</b><br/>Auto ABS Multi-Tranche", table_text), Paragraph("MIN, MAX, conditional branching, sequential priority", table_text), Paragraph("Model sequential priority of payments: senior servicing fees, Class A/B/C interest and principal allocations.", table_text), Paragraph("Zero waterfall leakage; tranches amortise in sequence", table_text)],
    [Paragraph("<b>6</b>", table_text), Paragraph("<b>Structural Triggers</b><br/>Credit Card ABS", table_text), Paragraph("Complex nested IF, logical OR (||), cash trap switches", table_text), Paragraph("Monitor Overcollateralisation and Interest Coverage triggers; simulate early amortisation cash divert upon breach.", table_text), Paragraph("Breach alert trips immediately; cash trapped to Senior", table_text)],
    [Paragraph("<b>7</b>", table_text), Paragraph("<b>IFRS 9 ECL Arena</b><br/>Commercial Mortgages", table_text), Paragraph("Staging predicates, PD term structures, LGD haircuts", table_text), Paragraph("Classify facilities into Stage 1, 2, 3; compute 12-month and lifetime ECL; crosscheck against Excel model.", table_text), Paragraph("Zero staging misclassifications; 0.00 Excel variance", table_text)],
    [Paragraph("<b>8</b>", table_text), Paragraph("<b>Crisis Commander</b><br/>Multi-Asset Mega Pool", table_text), Paragraph("Dynamic stress parameters, multi-pool cross-filtering", table_text), Paragraph("Navigate simulated 2008-scale systemic crisis: simultaneous default surge, liquidity freeze, and rating downgrade.", table_text), Paragraph("Solve crisis dashboard in <60 mins; Senior CE intact", table_text)]
]
t_levels = Table(levels_data, colWidths=[30, 94, 110, 190, 80])
t_levels.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), NAVY),
    ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
    ('TOPPADDING', (0,0), (-1,-1), 3),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ('LEFTPADDING', (0,0), (-1,-1), 4),
    ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHT_BG])
]))
story.append(t_levels)
story.append(Spacer(1, 8))

story.append(Paragraph("B2.2 Achievement Badges System (25 Specialized Badges)", h2_style))
story.append(Paragraph(
    "To reward technical mastery, players earn experience points (XP) and unlock 25 specialized achievement badges categorized across core competencies:",
    body_style
))

badges_data = [
    [Paragraph("<b>Badge Name</b>", table_header), Paragraph("<b>Competency Category</b>", table_header), Paragraph("<b>Unlock Requirement / Technical Challenge</b>", table_header), Paragraph("<b>XP Award</b>", table_header)],
    [Paragraph("<b>Context Ninja</b>", table_text), Paragraph("DAX Engineering", table_text), Paragraph("Author 10+ CALCULATE measures modifying filter context without syntax errors", table_text), Paragraph("+500 XP", table_text)],
    [Paragraph("<b>Iterator Maestro</b>", table_text), Paragraph("DAX Engineering", table_text), Paragraph("Build 15+ SUMX/AVERAGEX measures computing weighted portfolio metrics", table_text), Paragraph("+750 XP", table_text)],
    [Paragraph("<b>DAX Master</b>", table_text), Paragraph("DAX Engineering", table_text), Paragraph("Implement all 88 production-grade measures executing in under 100ms", table_text), Paragraph("+1,500 XP", table_text)],
    [Paragraph("<b>Virtual Virtuoso</b>", table_text), Paragraph("DAX Engineering", table_text), Paragraph("Author dynamic HHI and pool stratification using SUMMARIZE and ADDCOLUMNS", table_text), Paragraph("+1,000 XP", table_text)],
    [Paragraph("<b>Time Bender</b>", table_text), Paragraph("Time Intelligence", table_text), Paragraph("Build rolling 3M averages and period-over-period comparison measures", table_text), Paragraph("+600 XP", table_text)],
    [Paragraph("<b>Waterfall Wizard</b>", table_text), Paragraph("Structural Mechanics", table_text), Paragraph("Construct complete sequential cash flow waterfall with zero payment misallocation", table_text), Paragraph("+1,250 XP", table_text)],
    [Paragraph("<b>Trigger Tracker</b>", table_text), Paragraph("Structural Mechanics", table_text), Paragraph("Configure automated OC and IC trigger covenant tests with conditional alerts", table_text), Paragraph("+800 XP", table_text)],
    [Paragraph("<b>Cash Trap Commander</b>", table_text), Paragraph("Structural Mechanics", table_text), Paragraph("Successfully divert excess spread to deleverage senior debt upon trigger breach", table_text), Paragraph("+1,000 XP", table_text)],
    [Paragraph("<b>ECL Champion</b>", table_text), Paragraph("IFRS 9 Modeling", table_text), Paragraph("Classify 500 loans into Stages 1, 2, 3 and compute lifetime provisions", table_text), Paragraph("+1,200 XP", table_text)],
    [Paragraph("<b>Zero Variance</b>", table_text), Paragraph("Model Governance", table_text), Paragraph("Cross-validate DAX ECL against Excel model with 0.00 mathematical discrepancy", table_text), Paragraph("+1,500 XP", table_text)],
    [Paragraph("<b>Roll Rate Specialist</b>", table_text), Paragraph("Credit Surveillance", table_text), Paragraph("Derive empirical 8x8 transition probability matrix across 6,000 snapshots", table_text), Paragraph("+1,000 XP", table_text)],
    [Paragraph("<b>Early Warning Hero</b>", table_text), Paragraph("Credit Surveillance", table_text), Paragraph("Detect 3 portfolio deterioration signals before rating agency downgrade", table_text), Paragraph("+1,000 XP", table_text)],
    [Paragraph("<b>Vintage Pioneer</b>", table_text), Paragraph("Credit Surveillance", table_text), Paragraph("Construct static pool cumulative loss curves across 15 origination cohorts", table_text), Paragraph("+850 XP", table_text)],
    [Paragraph("<b>Stress Master</b>", table_text), Paragraph("Risk Stress Testing", table_text), Paragraph("Build interactive what-if parameters modeling 3.5x S&P LEVELS stress multiples", table_text), Paragraph("+1,100 XP", table_text)],
    [Paragraph("<b>Solvency Sentinel</b>", table_text), Paragraph("Risk Stress Testing", table_text), Paragraph("Calculate exact breakeven Constant Default Rate (CDR) to senior debt impairment", table_text), Paragraph("+1,250 XP", table_text)],
    [Paragraph("<b>Crisis Survivor</b>", table_text), Paragraph("Crisis Management", table_text), Paragraph("Complete Level 8 Crisis Mode within 60 minutes with Senior AAA rating intact", table_text), Paragraph("+2,500 XP", table_text)],
    [Paragraph("<b>Governance Guardian</b>", table_text), Paragraph("Security & Compliance", table_text), Paragraph("Implement Row-Level Security for 5 enterprise personas with zero data leakage", table_text), Paragraph("+1,000 XP", table_text)],
    [Paragraph("<b>STC Compliant</b>", table_text), Paragraph("Regulatory Mastery", table_text), Paragraph("Verify full compliance with RBI 2021 Simple, Transparent & Comparable standards", table_text), Paragraph("+1,000 XP", table_text)],
    [Paragraph("<b>MHP Enforcer</b>", table_text), Paragraph("Regulatory Mastery", table_text), Paragraph("Filter loan tapes to ensure 100% adherence to RBI 6-month Minimum Holding Period", table_text), Paragraph("+750 XP", table_text)],
    [Paragraph("<b>MRR Verifier</b>", table_text), Paragraph("Regulatory Mastery", table_text), Paragraph("Validate originator 10% Minimum Retention Requirement across all tranches", table_text), Paragraph("+750 XP", table_text)]
]
t_badges = Table(badges_data, colWidths=[94, 94, 256, 60])
t_badges.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), NAVY),
    ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
    ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ('LEFTPADDING', (0,0), (-1,-1), 4),
    ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHT_BG])
]))
story.append(t_badges)
story.append(Spacer(1, 8))
'''

# Find insertion point in Part B
target_b = 'story.append(Paragraph("SECTION B3: 1000-POINT SCORING FRAMEWORK'
if target_b in code:
    code = code.replace(target_b, part_b_expansion + '\n' + target_b)
    print("Successfully inserted Part B expansion")
else:
    print("Could not find target in Part B")

# Save updated script
with open(r'C:\Users\Acer\Downloads\Zetheta\Project 1A\scratch\build_pdf_report.py', 'w', encoding='utf-8') as f:
    f.write(code)
