import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

folder = r'C:\Users\Acer\Downloads\Zetheta\Project 1\Project 1A'
output_pdf = os.path.join(folder, '483553A_Anant_Project1A_Feedback.pdf')

class FeedbackNumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont('Helvetica', 8)
        self.setFillColor(colors.HexColor('#64748B'))
        
        # Header
        self.drawString(54, 755, 'ZeTheta Algorithms | Project 1A: Securitisation AI Agent | Candidate Feedback & Reflection')
        self.drawRightString(558, 755, 'CONFIDENTIAL SUBMISSION')
        self.setStrokeColor(colors.HexColor('#CBD5E1'))
        self.setLineWidth(0.5)
        self.line(54, 748, 558, 748)
        
        # Footer
        self.line(54, 45, 558, 45)
        self.drawString(54, 34, 'Candidate: Anant (ID: 483553A) | Project 1A: Feedback & Video Submission Guide')
        self.drawRightString(558, 34, f'Page {self._pageNumber} of {page_count}')
        self.restoreState()

doc = SimpleDocTemplate(
    output_pdf,
    pagesize=letter,
    leftMargin=54,
    rightMargin=54,
    topMargin=54,
    bottomMargin=54
)

styles = getSampleStyleSheet()

# Corporate Palette
NAVY = colors.HexColor('#1B365D')
STEEL = colors.HexColor('#4A777A')
GOLD = colors.HexColor('#D4AF37')
DARK = colors.HexColor('#1E293B')
MUTED = colors.HexColor('#64748B')
LIGHT_BG = colors.HexColor('#F8FAFC')
BORDER_COLOR = colors.HexColor('#E2E8F0')

title_style = ParagraphStyle(
    'FeedbackTitle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=22,
    leading=26,
    textColor=NAVY,
    alignment=1,
    spaceAfter=10
)
subtitle_style = ParagraphStyle(
    'FeedbackSub',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=15,
    textColor=STEEL,
    alignment=1,
    spaceAfter=20
)
h1_style = ParagraphStyle(
    'FeedbackH1',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=17,
    textColor=NAVY,
    spaceBefore=14,
    spaceAfter=6,
    keepWithNext=True
)
h2_style = ParagraphStyle(
    'FeedbackH2',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=10,
    leading=14,
    textColor=STEEL,
    spaceBefore=8,
    spaceAfter=4,
    keepWithNext=True
)
body_style = ParagraphStyle(
    'FeedbackBody',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9,
    leading=13.5,
    textColor=DARK,
    spaceAfter=6
)
bullet_style = ParagraphStyle(
    'FeedbackBullet',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=8.5,
    leading=12.5,
    textColor=DARK,
    leftIndent=15,
    firstLineIndent=-10,
    spaceAfter=4
)
script_style = ParagraphStyle(
    'ScriptBody',
    parent=styles['Normal'],
    fontName='Helvetica-Oblique',
    fontSize=9,
    leading=13.5,
    textColor=colors.HexColor('#0F172A'),
    spaceAfter=6
)
cue_style = ParagraphStyle(
    'CueBody',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=8.5,
    leading=11,
    textColor=GOLD,
    spaceBefore=4,
    spaceAfter=2
)
table_text = ParagraphStyle(
    'TableText',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=8,
    leading=10.5,
    textColor=DARK
)
table_header = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=8.5,
    leading=11,
    textColor=colors.white,
    alignment=1
)

story = []

# Title & Metadata
story.append(Paragraph("ZETHETA ALGORITHMS | PROJECT 1A", ParagraphStyle('TopOrg', fontName='Helvetica-Bold', fontSize=10, textColor=STEEL, alignment=1, spaceAfter=4)))
story.append(Paragraph("CANDIDATE FEEDBACK & EXPERIENCE REPORT", title_style))
story.append(Paragraph("Project 1A: Data Analyst Securitisation | Reflection, Learning Outcomes & Spoken Video Script", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1.5, color=GOLD, spaceAfter=14, spaceBefore=0))

meta_rows = [
    [Paragraph("<b>Candidate Name</b>", table_text), Paragraph("Anant", table_text), Paragraph("<b>Project Code</b>", table_text), Paragraph("483553A", table_text)],
    [Paragraph("<b>Submission Track</b>", table_text), Paragraph("Data Analyst Securitisation", table_text), Paragraph("<b>Submission Stage</b>", table_text), Paragraph("Feedback & Video Evaluation", table_text)],
    [Paragraph("<b>Assumed Institution</b>", table_text), Paragraph("HDFC Bank Auto Finance", table_text), Paragraph("<b>Core Competency</b>", table_text), Paragraph("DAX, IFRS 9 ECL, Waterfalls", table_text)],
    [Paragraph("<b>GitHub Repository</b>", table_text), Paragraph("AnantSoni360/ZeTheta-Data-Analyst", table_text), Paragraph("<b>Submission Date</b>", table_text), Paragraph("29-November-2026", table_text)]
]
t_m = Table(meta_rows, colWidths=[100, 152, 100, 152])
t_m.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
    ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(t_m)
story.append(Spacer(1, 10))

# Section 1: Executive Reflection
story.append(Paragraph("1. Executive Reflection: Bridging Academic Concepts to Real-World Pressures", h1_style))
story.append(Paragraph(
    "Engaging with <b>Project 1A: Data Analyst Securitisation</b> was a transformative experience that dramatically reshaped my understanding "
    "of institutional structured finance. In academic coursework and conventional online certificates, securitisation is often presented "
    "in broad, theoretical strokes: pooling loans, creating tranches, and computing textbook yields. However, this project thrust me directly into "
    "the messy, demanding reality that financial data analysts encounter within investment banking credit committees, rating agency surveillance teams, "
    "and NBFC risk desks.",
    body_style
))
story.append(Paragraph(
    "Working with assumed bank data extracted from SAP/ERP systems covering 500 auto loan facilities across 58 complex data fields immediately revealed "
    "the sheer gulf between textbook theory and enterprise execution. In the real world, client and employer expectations frequently demand that an analyst "
    "not only write syntactically correct DAX code, but also understand the legal, regulatory, and structural consequences of every single metric. "
    "A miscalculated loss allocation can misstate capital reserve requirements by millions, while an unnoticed delinquency migration can delay early amortisation "
    "covenants, exposing senior investors to unmitigated credit risk. This project taught me that true professional competence lies in the seamless synthesis "
    "of quantitative data engineering and deep regulatory domain awareness.",
    body_style
))

# Section 2: Soft Skills Under Pressure
story.append(Paragraph("2. Soft Skills, Problem-Solving & Navigating High-Stakes Ambiguity", h1_style))
story.append(Paragraph(
    "As emphasized in the project prompt, soft skills and mental resilience proved far more critical than raw academic scores. Throughout the 15-day development "
    "cycle, I encountered multiple high-friction technical hurdles that required structured problem-solving and critical thinking:",
    body_style
))

soft_bullets = [
    "<b>Intellectual Resilience in the Face of Complexity:</b> Confronting the mandate to author 88 distinct DAX measures—spanning complex context transitions, virtual table stratifications, and iterative SUMX calculations—initially felt overwhelming. By decomposing the challenge into logical functional modules (Pool Health, Yields, Delinquency, Waterfall, IFRS 9 ECL, and Stress Testing), I transformed an intimidating specification into an orderly, systematic engineering sprint.",
    "<b>Auditing & Mathematical Integrity:</b> When cross-checking the IFRS 9 Expected Credit Loss model, initial aggregate approximations failed to reconcile. Rather than cutting corners, I built a loan-by-loan mathematical crosscheck in Excel across all 500 loan facilities (multiplying EAD, 12M/Lifetime PD, and collateral LGD), rigorously verifying that the Power BI DAX engine produced zero variance against audited spreadsheet formulas.",
    "<b>Translating Complex Quantitative Data into Executive Narrative:</b> Writing the 42-page technical master report and designing the 10-slide executive deck honed my ability to communicate with diverse stakeholders. While a risk modeler requires technical formula syntax and VertiPaq engine execution times, a Chief Investment Officer or Credit Committee member requires clear, concise executive intelligence: trigger pass/fail status, breakeven CDR margins of safety (40.66%), and rating agency capital adequacy.",
    "<b>Managing Real-World Regulatory Ambiguity:</b> Navigating the Reserve Bank of India's revised September 2021 Master Directions required reading dense statutory gazettes and translating legal covenants (such as the 10% Minimum Retention Requirement and 6-month Minimum Holding Period) into explicit, formula-driven DAX filter predicates."
]
for b in soft_bullets:
    story.append(Paragraph(b, bullet_style))

story.append(PageBreak())

# Section 3: Technical Mastery
story.append(Paragraph("3. Technical Mastery & Key Analytical Achievements", h1_style))
story.append(Paragraph(
    "Through hands-on implementation across Power BI Desktop, DAX Studio, Excel Power Pivot, and Python, I achieved complete mastery over the structured credit lifecycle:",
    body_style
))

tech_data = [
    [Paragraph("<b>Technical Domain</b>", table_header), Paragraph("<b>Key Breakthrough / Delivered Artifact</b>", table_header), Paragraph("<b>Empirical Insight Derived</b>", table_header)],
    [Paragraph("<b>88-Measure DAX Library</b>", table_text), Paragraph("Engineered 88 production-grade measures across 9 display folders; profiled in DAX Studio.", table_text), Paragraph("100% of measures achieve sub-100ms execution latency (<30ms median), ensuring lightning-fast interactive cross-filtering.", table_text)],
    [Paragraph("<b>IFRS 9 ECL Staging</b>", table_text), Paragraph("Three-stage loan classification (Stage 1: 12M ECL, Stage 2: Lifetime ECL, Stage 3: Default).", table_text), Paragraph("Total provision of INR 11.66M (3.67% portfolio coverage). Verified 0.00 variance between Power BI and Excel models.", table_text)],
    [Paragraph("<b>Empirical Roll Rate Matrix</b>", table_text), Paragraph("Processed 6,000 monthly snapshots (Dec 2023 - Oct 2024) into an 8x8 transition probability matrix.", table_text), Paragraph("Discovered that 53.17% of 1-29 DPD loans cure back to Current, while 60+ DPD marks an irreversible roll-to-loss threshold.", table_text)],
    [Paragraph("<b>Cash Flow Waterfall Engine</b>", table_text), Paragraph("Sequential 8-step priority of payments allocating collections across Class A (AAA), Class B (AA), and Equity.", table_text), Paragraph("Detected Mezzanine OC trigger breach (108.68% vs >=110%), successfully engaging automated cash traps to deleverage Class A debt.", table_text)],
    [Paragraph("<b>Static Pool Vintage Curves</b>", table_text), Paragraph("Tracked 15 quarterly cohorts (2021-Q1 to 2024-Q3) up to MOB 36.", table_text), Paragraph("Identified classic front-loaded auto loan loss curve peaking between MOB 14-20, with mature vintages settling at 2.45% - 2.60% CNL.", table_text)],
    [Paragraph("<b>Securitisation Risk Arena</b>", table_text), Paragraph("Designed comprehensive browser-based gamified training simulation concept.", table_text), Paragraph("8-level campaign, 1000-point rubric, proctored hiring mode, and 5-year B2B SaaS commercial model (₹18.15 Cr revenue by Year 5).", table_text)]
]
t_tech = Table(tech_data, colWidths=[120, 184, 200])
t_tech.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), NAVY),
    ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHT_BG])
]))
story.append(t_tech)
story.append(Spacer(1, 8))

# Section 4: Feedback on Curriculum
story.append(Paragraph("4. Constructive Feedback for ZeTheta Algorithms", h1_style))
story.append(Paragraph(
    "The Securitisation AI Agent project is, without hesitation, one of the most rigorous, industry-relevant financial analytics curriculums "
    "I have experienced. ZeTheta's philosophy of forcing candidates to grapple with unsterilized SAP/ERP-scale datasets, multi-tranche structural waterfalls, "
    "and regulatory compliance mirrors real-world corporate expectations with high fidelity. Two specific recommendations to make the program even more powerful:<br/>"
    "• <i>Integration of Automated Unit Testing in the Pipeline:</i> Mandating Python-based unit tests for mathematical models (similar to the 9/9 automated tests "
    "developed in this submission) provides students with immediate feedback on mathematical accuracy before final compilation.<br/>"
    "• <i>Live Model Deployment Sandboxes:</i> Expanding the Securitisation Risk Arena into a live interactive web app where students can test each other's "
    "DAX models against synthetic economic shock generators would further elevate peer learning.",
    body_style
))

story.append(PageBreak())

# Section 5: Official Spoken Transcript / Video Recording Script
story.append(Paragraph("5. Official Spoken Transcript / 1-to-3 Minute Video Recording Script", h1_style))
story.append(Paragraph(
    "Below is the complete, word-for-word spoken transcript prepared for the 1-to-5 minute video submission requested on the ZeTheta portal. "
    "This script is tailored to showcase executive clarity, soft skills, and deep structured finance domain mastery:",
    body_style
))
story.append(HRFlowable(width="100%", thickness=0.5, color=STEEL, spaceAfter=8, spaceBefore=0))

script_lines = [
    ("STAGE DIRECTION: Look directly into camera, confident posture, clear spoken tone, business casual attire.", ""),
    ("PART 1: CANDIDATE INTRODUCTION & PROJECT OVERVIEW (0:00 - 0:30)", 
     "\"Hello everyone. My name is Anant, candidate ID 483553A, and today I am excited to present my submission for Project 1A: Data Analyst Securitisation "
     "under the ZeTheta Algorithms program. Over the past 15 days, I developed an enterprise-scale securitisation risk assessment platform analyzing an assumed "
     "bank auto loan portfolio of 500 facilities with an initial pool balance of INR 54.6 crore, amortised to INR 31.8 crore at a pool factor of 0.5819.\""),
    
    ("PART 2: NAVIGATING REAL-WORLD COMPLEXITY & SOFT SKILLS (0:30 - 1:15)",
     "\"This project was an incredible test of resilience and problem-solving. In textbooks, financial modeling seems linear, but in the real world, "
     "client expectations demand that your technical output directly protects investor capital. When I analyzed the 6,000 monthly DPD snapshot records, "
     "I realized that managing credit risk is dynamic. I had to manage ambiguity, fact-check primary regulatory circulars like the RBI September 2021 framework, "
     "and maintain the discipline to cross-verify every single calculation. Soft skills—especially intellectual tenacity, attention to detail, and the ability "
     "to synthesize dense quantitative data into executive insights—were just as vital as writing code.\""),
     
    ("PART 3: CORE TECHNICAL BREAKTHROUGHS (1:15 - 2:05)",
     "\"On the technical front, I authored an exhaustive library of 88 production-grade DAX measures in Microsoft Power BI, achieving sub-100 millisecond execution times. "
     "I built a complete three-stage IFRS 9 Expected Credit Loss model totaling INR 1.17 crore in balance sheet provisions, verifying a 0.00 mathematical variance "
     "against my audited Excel model. In our cash flow waterfall, I modeled sequential allocations across Class A AAA notes, Class B mezzanine notes, and equity. "
     "Crucially, our model detected a Mezzanine Overcollateralisation breach at 108.68% and a 30+ DPD delinquency breach at 14.11%, successfully engaging automated "
     "cash traps to divert excess spread and accelerate senior debt deleveraging.\""),
     
    ("PART 4: GAMIFIED SIMULATION ARENA & CLOSING REFLECTION (2:05 - 2:45)",
     "\"Finally, I conceptualized the Securitisation Risk Arena—a browser-based gamified simulation platform featuring an 8-level campaign, a 1000-point scoring engine, "
     "and a dual-revenue SaaS business model designed to train the next generation of structured finance analysts. I want to thank the ZeTheta team for designing such "
     "a rigorous, industry-grade project. It has significantly elevated my job readiness, and I look forward to contributing these structured finance and advanced analytics "
     "skills to leading institutions. Thank you!\""),
    
    ("STAGE DIRECTION: Smile, hold frame for 2 seconds, conclude recording.", "")
]

for section_title, spoken_text in script_lines:
    if "STAGE DIRECTION" in section_title:
        story.append(Paragraph(section_title, cue_style))
    else:
        story.append(Paragraph(section_title, ParagraphStyle('ScriptSec', fontName='Helvetica-Bold', fontSize=9, textColor=NAVY, spaceBefore=6, spaceAfter=2)))
        story.append(Paragraph(spoken_text, script_style))
    story.append(Spacer(1, 4))

doc.build(story, canvasmaker=FeedbackNumberedCanvas)
print(f"Feedback PDF successfully generated: {output_pdf}")
print(f"File size: {os.path.getsize(output_pdf):,} bytes")
