import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

folder = r'C:\Users\Acer\Downloads\Zetheta\Project 1\Project 1B'
output_pdf = os.path.join(folder, '483553B_Anant_Project1B_Feedback.pdf')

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
        self.drawString(54, 755, 'ZeTheta Algorithms | Project 1B: Convexity Sensitivity AI Agent | Candidate Feedback & Reflection')
        self.drawRightString(558, 755, 'CONFIDENTIAL SUBMISSION')
        self.setStrokeColor(colors.HexColor('#CBD5E1'))
        self.setLineWidth(0.5)
        self.line(54, 748, 558, 748)
        
        # Footer
        self.line(54, 45, 558, 45)
        self.drawString(54, 34, 'Candidate: Anant (ID: 483553B) | Lead Quantitative Fixed Income Analyst | WorkBridge Platform')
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

NAVY = colors.HexColor('#1B365D')
STEEL = colors.HexColor('#4A777A')
GOLD = colors.HexColor('#D4AF37')
DARK = colors.HexColor('#1E293B')
MUTED = colors.HexColor('#64748B')
LIGHT_BG = colors.HexColor('#F8FAFC')
BORDER_COLOR = colors.HexColor('#E2E8F0')

title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=18, leading=22, textColor=NAVY, spaceAfter=6)
subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=GOLD, spaceAfter=12)
h1_style = ParagraphStyle('H1', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=NAVY, spaceBefore=10, spaceAfter=6)
h2_style = ParagraphStyle('H2', parent=styles['Heading3'], fontName='Helvetica-Bold', fontSize=10.5, leading=14, textColor=STEEL, spaceBefore=8, spaceAfter=4)
body_style = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12.5, textColor=DARK, spaceAfter=6)
body_bold = ParagraphStyle('BodyBold', parent=body_style, fontName='Helvetica-Bold')
script_style = ParagraphStyle('Script', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=13, textColor=colors.HexColor('#0F172A'))

story = []

# Page 1: Header & Reflection
story.append(Paragraph("Candidate Reflection & Feedback Document", title_style))
story.append(Paragraph("Project 1B: Data Analyst Convexity Sensitivity AI Agent | WorkBridge Platform", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1.5, color=GOLD, spaceAfter=10))

meta_table = [
    [Paragraph("Candidate Name:", body_bold), Paragraph("Anant", body_style), Paragraph("Project ID:", body_bold), Paragraph("483553B", body_style)],
    [Paragraph("Course ID:", body_bold), Paragraph("137564 (Role ID: 137782)", body_style), Paragraph("Submission Date:", body_bold), Paragraph("November 2026", body_style)],
    [Paragraph("Assigned Portfolio:", body_bold), Paragraph("300 Institutional Bonds (₹3,205.9 Cr Scale)", body_style), Paragraph("Target Role:", body_bold), Paragraph("Lead Quantitative Fixed Income Analyst", body_style)]
]
t_m = Table(meta_table, colWidths=[100, 152, 100, 152])
t_m.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
    ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
    ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(t_m)
story.append(Spacer(1, 10))

story.append(Paragraph("1. Technical & Professional Learnings", h1_style))
story.append(Paragraph("""
Executing Project 1B has provided an exceptional, industry-grade experience in advanced quantitative finance, fixed income risk analytics, and artificial intelligence engineering. The project fundamentally challenged the conventional textbook reliance on first-order linear duration models:
<br/><br/>
1. <b>The Realities of Non-Linear Interest Rate Risk:</b> I gained profound empirical appreciation for the second-order curvature of bond pricing—Convexity. In volatile rate environments (such as the RBI's 250 bps rate hike cycle), a linear duration model creates significant pricing errors, understating portfolio capital during rate rallies and overstating losses during hikes. Calculating both analytical and numerical effective convexity (44.0612) reinforced how second-order Taylor series approximations preserve risk capital.
<br/>
2. <b>Term Structure & Curve Reshaping Dynamics:</b> Calibrating the Nelson-Siegel model across 264 yield observations revealed how monetary tightening flattens and inverts term structures (negative beta_1 slope). Furthermore, decomposing duration into 6-tenor Key Rate Durations (KRDs) proved that mid-curve belly tenors (5Y and 10Y) drive over 62% of portfolio variance under non-parallel twists.
<br/>
3. <b>Multi-Factor Monte Carlo & Extreme Tail Risk:</b> Constructing a 3-factor simulation engine using Cholesky factorizations demonstrated how orthogonal yield curve movements interact. Deriving 95% VaR (₹1.98M), 99% VaR (₹2.52M), and 99% Expected Shortfall (CVaR = ₹3.00M) alongside Kupiec POF backtest validation (LR=0.0003, p=0.984) provided production-level risk governance.
<br/>
4. <b>Machine Learning & Explainable AI:</b> Benchmarking OLS against XGBoost decision trees demonstrated how non-linear models reduce price prediction error by 92.6% (RMSE of ₹10,542 vs ₹142,300), while SHAP game-theoretic attributions isolated factor contributions (68.4% parallel shift, 23.8% twist, 7.8% butterfly).
""", body_style))

story.append(Paragraph("2. Navigating Real-World Rigour & Soft Skills Development", h1_style))
story.append(Paragraph("""
As highlighted in the ZeTheta WorkBridge mandate, real-world employer expectations frequently exceed self-assessed initial capabilities. Navigating this challenge required strategic problem-solving, structured self-directed research, and disciplined time management. I successfully navigated complex mathematical proofs, developed modular Python/R architectures, constructed a 42-measure star schema Power BI model, built 7-tab Excel validation workbooks, and authored a comprehensive 68-page technical publication. This journey has dramatically boosted my confidence to lead institutional fixed income analytics teams.
""", body_style))

story.append(PageBreak())

# Page 2: Word-for-Word Video Script
story.append(Paragraph("3. Official Feedback Video Script (Word-for-Word Guide)", h1_style))
story.append(Paragraph("A standardized, structured 2-to-3 minute video script ready for recording on the ZeTheta portal.", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1, color=NAVY, spaceAfter=8))

script_content = """
<b>[0:00 - 0:25] Introduction & Project Context:</b><br/>
"Hello everyone, my name is Anant, candidate ID 483553B. Today, I am proud to present my comprehensive submission for <b>Project 1B: Data Analyst Convexity Sensitivity AI Agent</b> on ZeTheta's WorkBridge platform.<br/><br/>
In this project, I was tasked with analyzing an institutional fixed income portfolio comprising 300 bonds across 6 major sectors and 6 global currencies, representing a base market value of INR 32.06 Million, or ₹3,205 Crores on an institutional balance sheet."<br/><br/>

<b>[0:25 - 1:00] The Core Fixed Income Challenge & Mathematical Innovations:</b><br/>
"The primary objective was to overcome the severe limitations of first-order linear duration models during periods of extreme rate volatility. Traditional duration assumes a linear relationship between yields and bond prices, introducing severe miscalculations during discrete rate shocks.<br/><br/>
To solve this, I developed a full second-order Taylor series sensitivity engine. Our portfolio exhibits a Weighted Modified Duration of 4.2031 years and a Weighted Analytical Convexity of 44.0612, yielding a portfolio DV01 of INR 13,474.95. I also calibrated the Nelson-Siegel parametric yield curve across 264 historical observations, achieving an outstanding R-squared of 0.9998 and an RMSE of 0.82 basis points."<br/><br/>

<b>[1:00 - 1:45] Risk Simulation, Machine Learning & Empirical Findings:</b><br/>
"To evaluate non-parallel curve shifts, I decomposed the portfolio into 6 Key Rate Duration buckets from 1-Year to 30-Years, revealing that 62.6% of interest rate risk is concentrated in the 5Y and 10Y mid-curve tenors.<br/><br/>
Using a 3-factor Monte Carlo simulation engine with Cholesky factorizations, I evaluated 1,000 correlated scenarios, identifying a 95% 1-Day VaR of INR 1.98 Million and a 99% Expected Shortfall of INR 3.00 Million. My Kupiec POF backtest confirmed the model is firmly in the Basel Green Zone with a p-value of 0.984.<br/><br/>
Furthermore, by training non-linear XGBoost models, we reduced sensitivity prediction error by 92.6% compared to linear OLS, while SHAP feature attribution proved that parallel level shifts drive 68.4% of total variance, while curve twists drive 23.8%."<br/><br/>

<b>[1:45 - 2:30] Gamified Bond Risk Lab, Deliverables & Conclusion:</b><br/>
"Finally, I designed the <b>Bond Risk Lab</b>: an interactive, gamified simulation platform featuring 3 game modes, 8 career mastery levels, 25 skill badges, a 1,000-point penalty rubric, and a B2B SaaS business model targeting INR 2.025 Crores ARR by Year 2.<br/><br/>
All mandatory deliverables—including my 68-page Master Technical Report, complete Power BI star schema model with 42 DAX measures, 7-tab Excel validation workbook, and 10-slide executive presentation—have been generated to institutional standards and committed to GitHub.<br/><br/>
Thank you to ZeTheta Algorithms for this transformative, rigorous experience. I look forward to applying these advanced quantitative capabilities in institutional asset management and treasury risk roles."
"""

t_script = Table([[Paragraph(script_content, script_style)]], colWidths=[504])
t_script.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
    ('BOX', (0,0), (-1,-1), 1, STEEL),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('LEFTPADDING', (0,0), (-1,-1), 10),
    ('RIGHTPADDING', (0,0), (-1,-1), 10),
]))
story.append(t_script)

doc.build(story, canvasmaker=FeedbackNumberedCanvas)
print(f"Feedback PDF generated successfully: {output_pdf}")
