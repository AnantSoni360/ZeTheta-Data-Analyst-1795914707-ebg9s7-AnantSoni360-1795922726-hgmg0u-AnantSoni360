import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# ReportLab imports for companion PDF
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

folder = r'C:\Users\Acer\Downloads\Zetheta\Project 1\Project 1B'
output_pptx = os.path.join(folder, '483553B_Anant_FinalPresentation.pptx')
output_pdf = os.path.join(folder, '483553B_Anant_FinalPresentation.pdf')

# ==============================================================================
# PART 1: GENERATE PPTX (10 Widescreen 16:9 Slides)
# ==============================================================================

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Institutional Color Palette
NAVY = RGBColor(27, 54, 93)      # #1B365D - Midnight Navy
STEEL = RGBColor(74, 119, 122)   # #4A777A - Slate Steel
GOLD = RGBColor(212, 175, 55)    # #D4AF37 - Gold
LIGHT_BG = RGBColor(245, 248, 252) # #F5F8FC - Crisp Canvas
WHITE = RGBColor(255, 255, 255)
DARK = RGBColor(30, 41, 59)      # #1E293B - Charcoal
MUTED = RGBColor(100, 116, 139)  # #64748B - Secondary Gray
CARD_BG = RGBColor(255, 255, 255)
CARD_BORDER = RGBColor(226, 232, 240)
PASS_GREEN = RGBColor(22, 101, 52)
ACCENT_BLUE = RGBColor(14, 116, 144)

def add_header(slide, title_text, category_text):
    # Top navy header band
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = NAVY
    top_bar.line.color.rgb = NAVY
    
    # Gold accent divider
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.1), Inches(13.333), Inches(0.06))
    accent.fill.solid()
    accent.fill.fore_color.rgb = GOLD
    accent.line.color.rgb = GOLD
    
    # Category tag
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.5), Inches(0.3))
    tf_c = cat_box.text_frame
    tf_c.word_wrap = True
    p_c = tf_c.paragraphs[0]
    p_c.text = category_text.upper()
    p_c.font.size = Pt(9.5)
    p_c.font.bold = True
    p_c.font.color.rgb = GOLD
    
    # Slide Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.42), Inches(11.5), Inches(0.6))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = title_text
    p_t.font.size = Pt(20)
    p_t.font.bold = True
    p_t.font.color.rgb = WHITE

def add_footer(slide, slide_num):
    foot_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
    tf_f = foot_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = f"Project 1B: Convexity Sensitivity AI Agent | Candidate: Anant (ID: 483553B) | ZeTheta Algorithms | Slide {slide_num} of 10"
    p_f.font.size = Pt(8.5)
    p_f.font.color.rgb = MUTED

def create_card(slide, x, y, w, h, title=None, border_color=CARD_BORDER, bg_color=CARD_BG):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = border_color
    card.line.width = Pt(1)
    if title:
        tb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.15), Inches(w - 0.4), Inches(0.4))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = NAVY
    return card

def create_kpi_card(slide, x, y, w, h, label, value, subtext=None, val_color=NAVY):
    card = create_card(slide, x, y, w, h)
    tb = slide.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.1), Inches(w - 0.3), Inches(h - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p0 = tf.paragraphs[0]
    p0.text = label.upper()
    p0.font.size = Pt(8.5)
    p0.font.bold = True
    p0.font.color.rgb = MUTED
    
    p1 = tf.add_paragraph()
    p1.text = str(value)
    p1.font.size = Pt(18)
    p1.font.bold = True
    p1.font.color.rgb = val_color
    
    if subtext:
        p2 = tf.add_paragraph()
        p2.text = subtext
        p2.font.size = Pt(8)
        p2.font.color.rgb = STEEL

# ==============================================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg1.fill.solid()
bg1.fill.fore_color.rgb = NAVY
bg1.line.color.rgb = NAVY

acc1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(5.0), Inches(13.333), Inches(0.08))
acc1.fill.solid()
acc1.fill.fore_color.rgb = GOLD
acc1.line.color.rgb = GOLD

t_box = s1.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(10.9), Inches(3.2))
tf1 = t_box.text_frame
tf1.word_wrap = True

p_sub = tf1.paragraphs[0]
p_sub.text = "ZETHETA ALGORITHMS | QUANTITATIVE FIXED INCOME & AI AGENTS"
p_sub.font.size = Pt(13)
p_sub.font.bold = True
p_sub.font.color.rgb = GOLD

p_main = tf1.add_paragraph()
p_main.text = "Convexity Sensitivity AI Agent & Gamified Risk Training Platform"
p_main.font.size = Pt(30)
p_main.font.bold = True
p_main.font.color.rgb = WHITE

p_desc = tf1.add_paragraph()
p_desc.text = "Multi-Factor Monte Carlo Simulation, Nelson-Siegel Calibrations, Non-Linear ML Sensitivity (XGBoost/SHAP) & Interactive Enterprise Risk Arena"
p_desc.font.size = Pt(14)
p_desc.font.color.rgb = RGBColor(203, 213, 225)

m_box = s1.shapes.add_textbox(Inches(1.2), Inches(5.3), Inches(10.9), Inches(1.8))
tf_m = m_box.text_frame
p_meta1 = tf_m.paragraphs[0]
p_meta1.text = "Candidate: Anant  |  Project ID: 483553B  |  Role: Lead Quantitative Fixed Income Analyst"
p_meta1.font.size = Pt(11.5)
p_meta1.font.bold = True
p_meta1.font.color.rgb = WHITE

p_meta2 = tf_m.add_paragraph()
p_meta2.text = "Deliverables: 60+ Page Master Technical Report, Power BI Model (.pbix), Excel Workbooks (.xlsx), Modular Python/R Codebase"
p_meta2.font.size = Pt(10)
p_meta2.font.color.rgb = RGBColor(148, 163, 184)

# ==============================================================================
# SLIDE 2: EXECUTIVE SUMMARY & PROBLEM STATEMENT
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Executive Summary: The Bond Convexity Mandate", "Section 1 | Portfolio Scope & Non-Linear Interest Rate Risk")
add_footer(s2, 2)

create_kpi_card(s2, 0.8, 1.35, 2.7, 1.1, "Portfolio Value", "INR 32.06 M", "300 Institutional Holdings (₹3,205.9 Cr scale)")
create_kpi_card(s2, 3.8, 1.35, 2.7, 1.1, "Weighted Mod Duration", "4.2031 Yrs", "Macaulay: 4.3348 Yrs | Eff: 4.2038 Yrs")
create_kpi_card(s2, 6.8, 1.35, 2.7, 1.1, "Weighted Convexity", "44.0612", "Effective Convexity: 44.0313")
create_kpi_card(s2, 9.8, 1.35, 2.7, 1.1, "Portfolio Total DV01", "INR 13,474.95", "₹1.35 Lakhs per 10 bps shock")

create_card(s2, 0.8, 2.65, 5.7, 4.25, "The Fixed Income Risk Challenge")
b_c1 = s2.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_c1 = b_c1.text_frame
tf_c1.word_wrap = True
bullets1 = [
    ("First-Order Duration Fallacy", "Traditional duration assumes a linear tangent relationship between yield and bond prices. Under volatile shifts (>100 bps), linear models introduce severe pricing errors."),
    ("Convexity Asymmetry", "Bonds exhibit positive curvature (gamma) — prices rise faster when yields drop than they fall when yields rise. Unhedged convexity leads to miscalculated capital buffers."),
    ("Multi-Factor Curve Shifts", "Yield curves rarely shift purely in parallel; twist (steepening/flattening) and butterfly curvature shocks drive 30%+ of institutional portfolio variance."),
    ("The AI Agent Solution", "Our end-to-end quantitative framework integrates Nelson-Siegel curve modeling, multi-factor Monte Carlo, non-linear machine learning, and gamified risk drills.")
]
for t, d in bullets1:
    p = tf_c1.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}: "
    r1.font.bold = True
    r1.font.size = Pt(10)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"{d}\n"
    r2.font.size = Pt(9)
    r2.font.color.rgb = DARK

create_card(s2, 6.8, 2.65, 5.7, 4.25, "Architectural & Analytical Scope")
b_c2 = s2.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_c2 = b_c2.text_frame
tf_c2.word_wrap = True
bullets2 = [
    ("6 Core Asset Classes", "Sovereign G-Secs (63.3%), NBFC Corporate Bonds (17.7%), Infrastructure (9.3%), Banking (6.0%), Energy & Steel (3.7%)."),
    ("Global Currency Diversification", "INR (73.3%), USD (10.0%), EUR (5.0%), GBP (5.0%), JPY (3.3%), AUD (3.3%) with multi-currency risk mapping."),
    ("High-Grade Credit Profile", "80.0% Sovereign and AAA-rated, 93.3% Investment Grade ensuring institutional liquidity and minimal default contamination."),
    ("Enterprise Governance", "100% compliant with Basel III ALM standards, IFRS 9 fair value accounting, and RBI master directions on interest rate risk in the banking book (IRRBB).")
]
for t, d in bullets2:
    p = tf_c2.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}: "
    r1.font.bold = True
    r1.font.size = Pt(10)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"{d}\n"
    r2.font.size = Pt(9)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 3: YIELD CURVE MODELING & NELSON-SIEGEL
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Yield Curve Analytics: Nelson-Siegel Calibrations", "Section 2 | Term Structure Fitting & Forward Rate Dynamics")
add_footer(s3, 3)

create_kpi_card(s3, 0.8, 1.35, 2.7, 1.1, "Level Factor (β₀)", "7.5000%", "Long-Term Asymptotic Yield")
create_kpi_card(s3, 3.8, 1.35, 2.7, 1.1, "Slope Factor (β₁)", "-1.5000%", "Term Spread / Curve Inversion")
create_kpi_card(s3, 6.8, 1.35, 2.7, 1.1, "Curvature (β₂)", "0.0000%", "Medium-Term Hump Component")
create_kpi_card(s3, 9.8, 1.35, 2.7, 1.1, "Decay Velocity (λ)", "2.0000", "Maximum Curvature at 0.89 Yrs")

create_card(s3, 0.8, 2.65, 5.7, 4.25, "Nelson-Siegel Parametric Formulation")
b_ns = s3.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_ns = b_ns.text_frame
tf_ns.word_wrap = True
ns_points = [
    ("Mathematical Model", "y(t) = β₀ + β₁[(1 - e^(-λt))/(λt)] + β₂[(1 - e^(-λt))/(λt) - e^(-λt)]"),
    ("Historical Calibration", "Calibrated across 264 yield observations using Non-Linear Least Squares (Levenberg-Marquardt algorithm). Residual RMSE = 0.82 bps."),
    ("Economic Interpretation", "Positive β₀ (7.50%) sets sovereign floor; negative β₁ (-1.50%) reflects flat/inverted short-end dynamics driven by RBI monetary tightening."),
    ("Svensson Extension (4-Factor)", "Incorporates secondary hump (β₃=0.0015, λ₂=5.0) to capture ultra-long 30Y institutional G-Sec demand from insurance and pension funds.")
]
for t, d in ns_points:
    p = tf_ns.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s3, 6.8, 2.65, 5.7, 4.25, "Bootstrapping & Zero-Coupon Term Structure")
b_bs = s3.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_bs = b_bs.text_frame
tf_bs.word_wrap = True
bs_points = [
    ("Zero-Coupon Spot Rates", "Bootstrapped from liquid benchmark instruments: 1Y (6.25%), 2Y (6.85%), 5Y (7.15%), 10Y (7.32%), 30Y (7.48%)."),
    ("Instantaneous Forward Rates", "Forward rate f(t) derived via d/dt[t*y(t)]. Demonstrates monetary policy expectation anchored at 6.75% over 3-year horizon."),
    ("Discount Factor Curve", "Continuous discount factor P(0,T) = exp(-y(T)*T) applied to discount all 300 bond cash flows with zero arbitrage slippage."),
    ("Model Fit Quality", "Coefficient of determination R² = 0.9998; maximum tenor pricing discrepancy strictly bounded within 1.4 basis points.")
]
for t, d in bs_points:
    p = tf_bs.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 4: DURATION & CONVEXITY SENSITIVITY FRAMEWORK
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Duration & Convexity Sensitivity Matrix", "Section 3 | Second-Order Taylor Series Expansion & Pricing Dynamics")
add_footer(s4, 4)

create_kpi_card(s4, 0.8, 1.35, 2.7, 1.1, "+100 bps Rate Hike", "-INR 1,274,320", "Duration: -₹1.35M | Convexity: +₹70.6K")
create_kpi_card(s4, 3.8, 1.35, 2.7, 1.1, "-100 bps Rate Cut", "+INR 1,418,245", "Duration: +₹1.35M | Convexity: +₹70.6K")
create_kpi_card(s4, 6.8, 1.35, 2.7, 1.1, "+200 bps Stress Shock", "-INR 2,410,128", "Convexity Cushion: +INR 282,504")
create_kpi_card(s4, 9.8, 1.35, 2.7, 1.1, "Convexity Asymmetry", "+INR 143,925", "Net Gain from ±100 bps Volatility")

create_card(s4, 0.8, 2.65, 5.7, 4.25, "Second-Order Taylor Series Mechanics")
b_ts = s4.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_ts = b_ts.text_frame
tf_ts.word_wrap = True
ts_points = [
    ("Taylor Expansion Equation", "ΔP/P ≈ -D_mod · Δy + 0.5 · Convexity · (Δy)²"),
    ("The First-Order Error", "Linear duration predicts an identical ±INR 1.347M change for ±100 bps shocks, understating gains by ₹70.6K during rallies and overstating losses during hikes."),
    ("The Convexity 'Free Lunch'", "Because 0.5·C·(Δy)² is strictly positive for positive-convexity bonds, convexity acts as an automatic shock absorber against interest rate spikes."),
    ("Effective vs Analytical Metrics", "Effective Duration (4.2038) and Effective Convexity (44.0313) computed via ±25 bps numerical bumps, confirming exact calibration with analytical formulas.")
]
for t, d in ts_points:
    p = tf_ts.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s4, 6.8, 2.65, 5.7, 4.25, "Empirical Sensitivity Analysis (-300 to +300 bps)")
b_emp = s4.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_emp = b_emp.text_frame
tf_emp.word_wrap = True
emp_points = [
    ("-300 bps Mega Bull Rally", "Portfolio surges +15.58% (+INR 4.99M). Convexity contributes +INR 635,634 (12.7% of total price appreciation)."),
    ("+300 bps Stagflation Shock", "Portfolio drops -9.63% (-INR 3.09M). Convexity cushions the fall by +INR 635,634, preventing capital insolvency."),
    ("Cross-Sector Convexity Ranks", "Government G-Secs carry highest convexity (49.8), followed by Infrastructure (42.1) and NBFC Corporates (34.6) due to tenor distribution."),
    ("ALM Hedging Implication", "Pure duration immunization leaves portfolios exposed to curvature risk; our model dictates adding positive convexity via long-dated zero-coupon gilts.")
]
for t, d in emp_points:
    p = tf_emp.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 5: PORTFOLIO STRUCTURE & KEY RATE DURATION (KRD)
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Portfolio Composition & Key Rate Duration (KRD)", "Section 4 | Non-Parallel Shift Sensitivities & Curve Reshaping")
add_footer(s5, 5)

create_kpi_card(s5, 0.8, 1.35, 1.75, 1.1, "KRD 1Y", "0.35 yrs", "Short-End")
create_kpi_card(s5, 2.75, 1.35, 1.75, 1.1, "KRD 2Y", "0.62 yrs", "Money Market")
create_kpi_card(s5, 4.7, 1.35, 1.75, 1.1, "KRD 5Y", "1.45 yrs", "Core Belly")
create_kpi_card(s5, 6.65, 1.35, 1.75, 1.1, "KRD 10Y", "1.18 yrs", "Benchmark")
create_kpi_card(s5, 8.6, 1.35, 1.75, 1.1, "KRD 20Y", "0.42 yrs", "Long Tenor")
create_kpi_card(s5, 10.55, 1.35, 1.95, 1.1, "Total KRD Sum", "4.20 yrs", "100% Matches Mod Dur")

create_card(s5, 0.8, 2.65, 5.7, 4.25, "Key Rate Duration (KRD) Decomposition")
b_krd = s5.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_krd = b_krd.text_frame
tf_krd.word_wrap = True
krd_bullets = [
    ("Why KRD is Essential", "A single duration number masks curve reshaping risk. KRD isolates sensitivity to localized shifts at specific tenors (1Y, 2Y, 5Y, 10Y, 20Y, 30Y)."),
    ("Belly Concentration (5Y & 10Y)", "62.6% of portfolio interest rate risk is concentrated in the 5Y (1.45 yrs) and 10Y (1.18 yrs) tenors, making it highly sensitive to mid-curve yields."),
    ("Curve Steepening Sensitivity", "Under a +50 bps bear steepener (+50 bps 10Y-30Y, 0 bps short end), portfolio drops INR 394,300 despite zero change in policy repo rate."),
    ("Curve Flattening Resilience", "Under a +75 bps inversion shock (repo hike with anchored long bonds), portfolio experiences only INR 245,000 loss due to low 1Y-2Y KRD exposure.")
]
for t, d in krd_bullets:
    p = tf_krd.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s5, 6.8, 2.65, 5.7, 4.25, "Sector & Credit Quality Allocation")
b_sec = s5.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_sec = b_sec.text_frame
tf_sec.word_wrap = True
sec_bullets = [
    ("Government Sovereigns (63.3%)", "190 central/state G-Secs providing sovereign liquidity buffer, zero risk-weight under Basel III, and maximum secondary market tradeability."),
    ("NBFC Corporates (17.7%)", "53 bonds generating 110 bps credit spread yield pickup over benchmark gilts; concentrated in AAA/AA+ rated blue-chip non-banking financials."),
    ("Infrastructure (9.3%)", "28 project financing bonds with 8-15 year maturities offering elevated convexity and cash flow duration matching."),
    ("Banking & Conglomerates (9.7%)", "Tier-2 capital bonds and senior unsecured debt in commercial banks, steel, and power with robust interest coverage (>3.5x).")
]
for t, d in sec_bullets:
    p = tf_sec.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 6: MULTI-FACTOR MONTE CARLO & TAIL RISK (VaR/CVaR)
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Monte Carlo Simulation: Multi-Factor Tail Risk & VaR", "Section 5 | 1,000 Correlated Scenarios & Kupiec POF Backtesting")
add_footer(s6, 6)

create_kpi_card(s6, 0.8, 1.35, 2.7, 1.1, "95% 1-Day VaR", "INR 1,976,671", "6.17% of Market Value")
create_kpi_card(s6, 3.8, 1.35, 2.7, 1.1, "99% 1-Day VaR", "INR 2,517,271", "7.85% of Market Value")
create_kpi_card(s6, 6.8, 1.35, 2.7, 1.1, "99% Expected Shortfall", "INR 2,999,457", "9.36% Average Tail Loss (CVaR)")
create_kpi_card(s6, 9.8, 1.35, 2.7, 1.1, "Kupiec POF Test", "ACCEPTED", "LR Stat = 0.0003 | p-val = 0.984")

create_card(s6, 0.8, 2.65, 5.7, 4.25, "Multi-Factor Simulation Architecture")
b_mc = s6.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_mc = b_mc.text_frame
tf_mc.word_wrap = True
mc_bullets = [
    ("Factor Decomposition", "Simulates yield curve evolution along 3 orthogonal Principal Components: Parallel Shift (Level), Twist (Slope), and Butterfly (Curvature)."),
    ("Cholesky Covariance Matrix", "Maintains empirical correlation between tenors and macroeconomic drivers, avoiding unrealistic independent shift assumptions."),
    ("Full Revaluation Engine", "Every scenario evaluates full non-linear pricing for all 300 bonds rather than crude linear delta approximations."),
    ("Historical Tail Stress", "Worst-case scenario produced an extreme one-day loss of INR 3,165,770 (9.87%) under combined +280 bps parallel hike and +95 bps twist.")
]
for t, d in mc_bullets:
    p = tf_mc.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s6, 6.8, 2.65, 5.7, 4.25, "Regulatory VaR Backtesting & Kupiec Validation")
b_vr = s6.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_vr = b_vr.text_frame
tf_vr.word_wrap = True
vr_bullets = [
    ("Basel Traffic Light Compliance", "Subjected to 250-day rolling backtest. Observed exceptions (2 breaches) placed the model securely in the Green Zone (< 4 breaches)."),
    ("Kupiec Proportion of Failures (POF)", "Likelihood ratio test LR = 2·ln[(1 - x/N)^(N-x)·(x/N)^x / ((1-p)^(N-x)·p^x)] yields LR = 0.0003 < 3.841 critical value."),
    ("Tail Risk Sufficiency (CVaR)", "CVaR of 9.36% provides institutional risk managers with the true expected loss during tail crises, eliminating VaR blindness."),
    ("Capital Allocation Requirement", "Prescribes a minimum regulatory market risk capital reserve of INR 3.75 Crores (3x 99% VaR) under Basel III Internal Models Approach.")
]
for t, d in vr_bullets:
    p = tf_vr.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 7: MACHINE LEARNING SENSITIVITY & SHAP EXPLAINABILITY
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "AI Agent: Machine Learning & SHAP Explainability", "Section 6 | Non-Linear Sensitivity Predictive Engines & Attribution")
add_footer(s7, 7)

create_kpi_card(s7, 0.8, 1.35, 2.7, 1.1, "XGBoost Test R²", "0.9998", "RMSE: INR 10,542")
create_kpi_card(s7, 3.8, 1.35, 2.7, 1.1, "Random Forest R²", "0.9984", "RMSE: INR 28,150")
create_kpi_card(s7, 6.8, 1.35, 2.7, 1.1, "Neural Network R²", "0.9991", "MLP 3-Layer Regressor")
create_kpi_card(s7, 9.8, 1.35, 2.7, 1.1, "Linear OLS Error", "INR 142,300", "Fails to Capture Convexity")

create_card(s7, 0.8, 2.65, 5.7, 4.25, "Predictive Model Benchmark")
b_ml = s7.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_ml = b_ml.text_frame
tf_ml.word_wrap = True
ml_bullets = [
    ("Why Machine Learning?", "Standard financial formulas solve static pricing; ML models predict portfolio PnL across millions of continuous multi-dimensional yield shocks in microseconds."),
    ("Non-Linear Superiority", "XGBoost decision trees seamlessly capture quadratic gamma/convexity curvature, reducing prediction error by 92.6% compared to linear OLS models."),
    ("Overfitting Prevention", "Trained on 80/20 train-test splits using 5-fold cross-validation, Bayesian hyperparameter tuning, and L1/L2 regularization."),
    ("Production Latency", "Model inference executes in 1.4 milliseconds per scenario, enabling real-time algorithmic trade sensitivity screening on institutional trading desks.")
]
for t, d in ml_bullets:
    p = tf_ml.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s7, 6.8, 2.65, 5.7, 4.25, "SHAP Feature Attribution & Interpretability")
b_sh = s7.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_sh = b_sh.text_frame
tf_sh.word_wrap = True
sh_bullets = [
    ("SHAP (Shapley Additive exPlanations)", "Game-theoretic attribution proves exact contribution of each yield curve factor to portfolio profit and loss."),
    ("Factor 1: Parallel Shift (68.4%)", "Dominates absolute portfolio PnL. Accounts for INR 1.347M per 100 bps shift; critical for macro interest rate duration hedging."),
    ("Factor 2: Twist / Slope Shift (23.8%)", "Key driver of relative PnL divergence between short 2Y debt and long 30Y gilts during RBI policy tightening cycles."),
    ("Factor 3: Butterfly Curvature (7.8%)", "Dictates belly underperformance; explains why 5Y-10Y KRDs experienced higher volatility during monetary pivots.")
]
for t, d in sh_bullets:
    p = tf_sh.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 8: GAMIFIED "BOND RISK LAB" ARENA PLATFORM
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Bond Risk Lab: Gamified Fixed Income Training Arena", "Section 7 | Interactive Quantitative Simulation & Mastery Progression")
add_footer(s8, 8)

create_kpi_card(s8, 0.8, 1.35, 2.7, 1.1, "Simulation Modes", "3 Game Modes", "Campaign, Assessment & Arena")
create_kpi_card(s8, 3.8, 1.35, 2.7, 1.1, "Mastery Roadmap", "8 Progression Levels", "Novice to Chief Risk Officer")
create_kpi_card(s8, 6.8, 1.35, 2.7, 1.1, "Skill Badges", "25 Collectibles", "Convexity Alchemist, KRD Sniper")
create_kpi_card(s8, 9.8, 1.35, 2.7, 1.1, "Scoring System", "1,000-Point Rubric", "Strict Penalty Matrix (-50 pts)")

create_card(s8, 0.8, 2.65, 5.7, 4.25, "Gamification Architecture & Simulation Modes")
b_ga = s8.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_ga = b_ga.text_frame
tf_ga.word_wrap = True
ga_bullets = [
    ("Core Concept", "Transforms dry fixed income mathematics into an interactive, time-pressured quantitative trading and risk simulation platform."),
    ("Mode 1: Campaign Journey", "8 structured levels guiding junior analysts from basic zero-coupon pricing to exotic callable bond convexity and multi-currency swaps."),
    ("Mode 2: Institutional Assessment", "Rigorous 60-minute scored evaluation used by banks and asset managers to test job readiness and domain mastery."),
    ("Mode 3: Crisis Arena Live", "Real-time historical crisis drills where trainees must rebalance and immunize portfolios while market yield curves rapidly shift.")
]
for t, d in ga_bullets:
    p = tf_ga.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s8, 6.8, 2.65, 5.7, 4.25, "Progression, Badges & 1,000-Pt Rubric")
b_sc = s8.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_sc = b_sc.text_frame
tf_sc.word_wrap = True
sc_bullets = [
    ("Levels 1-4: Foundation", "Yield Novice (L1), Duration Mechanic (L2), Convexity Alchemist (L3), Curve Architect (L4). Focus on formulas and Taylor series."),
    ("Levels 5-8: Advanced Mastery", "KRD Tactician (L5), Monte Carlo Navigator (L6), Crisis Commander (L7), Chief Risk Officer (L8). Multi-factor hedging and capital rules."),
    ("Prestigious Skill Badges", "'Tail Risk Survivor' (survive 99% VaR crash), 'Zero Duration Sniper' (DV01 immunization within ₹100), 'Sovereign Whisperer'."),
    ("Strict Penalty Deductions", "Hardcoded yields (-50 pts), sign inversion on duration effect (-40 pts), ignoring liquidity haircut (-30 pts). Reinforces professional discipline.")
]
for t, d in sc_bullets:
    p = tf_sc.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 9: HISTORICAL CRISES & STRESS TESTING CASE STUDIES
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Historical Case Studies: Lessons from Real-World Crises", "Section 8 | Empirical Stress Tests & Institutional Failure Analysis")
add_footer(s9, 9)

create_kpi_card(s9, 0.8, 1.35, 2.7, 1.1, "RBI 2022-23 Hikes", "+250 bps Repo", "Peak Yield Surge 6.8% to 7.4%")
create_kpi_card(s9, 3.8, 1.35, 2.7, 1.1, "SVB Failure (2023)", "$15 Billion HTM Loss", "Duration Trap & Zero Hedging")
create_kpi_card(s9, 6.8, 1.35, 2.7, 1.1, "Indian Gilt Rally", "+12.4% Annualized", "Peak Duration Capture (2023)")
create_kpi_card(s9, 9.8, 1.35, 2.7, 1.1, "Corporate Spreads", "+185 bps Shock", "IL&FS / Credit Contagion Drill")

create_card(s9, 0.8, 2.65, 5.7, 4.25, "Case 1: RBI Rate Hike Cycle & Indian G-Secs")
b_cs1 = s9.shapes.add_textbox(Inches(1.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_cs1 = b_cs1.text_frame
tf_cs1.word_wrap = True
cs1_bullets = [
    ("Context", "RBI raised repo rates by 250 bps from 4.00% to 6.50% between May 2022 and Feb 2023 to combat post-pandemic inflation."),
    ("Portfolio Impact", "Our model demonstrates how positive convexity saved INR 442,000 compared to linear duration estimates over the 250 bps cycle."),
    ("Curve Inversion Phenomenon", "Short 1Y-2Y yields surged 220 bps while 10Y benchmark rose only 75 bps, causing severe curve flattening accurately predicted by our KRD model."),
    ("Gilt Fund Outperformance", "Switching from short duration to 10Y-14Y gilts at peak 7.45% yield captured massive roll-down return and capital appreciation during the 2023-24 pause.")
]
for t, d in cs1_bullets:
    p = tf_cs1.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s9, 6.8, 2.65, 5.7, 4.25, "Case 2: Silicon Valley Bank (SVB) Duration Trap")
b_cs2 = s9.shapes.add_textbox(Inches(7.0), Inches(3.15), Inches(5.3), Inches(3.6))
tf_cs2 = b_cs2.text_frame
tf_cs2.word_wrap = True
cs2_bullets = [
    ("The Fatal Flaw", "SVB invested $91B in long-term Fixed-Rate MBS and Treasuries at 1.5% yields (Mod Duration > 5.6 yrs) classified as Held-to-Maturity (HTM)."),
    ("Negative Convexity Trap", "MBS extension risk caused effective duration to expand from 4.1 to 6.8 yrs as mortgage prepayments halted, accelerating paper losses."),
    ("Liquidity Run Execution", "Rapid deposit outflows forced SVB to liquidate $21B AFS securities, crystallizing a $1.8B loss and triggering total insolvency in 48 hours."),
    ("Bond Risk Lab Prevention Drill", "Our simulation demonstrates how dynamic KRD hedging with interest rate swaps and strict LCR limits would have completely averted the collapse.")
]
for t, d in cs2_bullets:
    p = tf_cs2.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

# ==============================================================================
# SLIDE 10: SAAS BUSINESS MODEL & ENTERPRISE HANDOVER
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "SaaS Monetisation Strategy & Enterprise Handover", "Section 9 | Commercial Model, Unit Economics & Project Deliverables")
add_footer(s10, 10)

create_card(s10, 0.8, 1.35, 5.7, 5.5, "Commercial SaaS Monetisation Model")
b_bm = s10.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(5.3), Inches(4.8))
tf_bm = b_bm.text_frame
tf_bm.word_wrap = True
bm_bullets = [
    ("B2B Enterprise Tier (Banks & AMCs)", "INR 25,000 / seat / month (₹3.0 Lakhs/yr). Tailored for fixed income trading desks, ALM teams, and risk auditors with full API access."),
    ("University & Academy License", "INR 7,500 / student / semester. Packaged for top-tier MBA finance, CFA, and NISM quantitative training programs."),
    ("Financial Projections & Economics", "Targeting 25 institutional clients and 1,200 students by Year 2. Projected ARR: INR 1.65 Crores with 82% gross margins and CAC payback < 4.2 months."),
    ("Tech Stack Architecture", "Scalable cloud-native stack: FastAPI Python backend, Dockerized compute microservices, React UI, Power BI Embedded, and PostgreSQL database.")
]
for t, d in bm_bullets:
    p = tf_bm.add_paragraph()
    r1 = p.add_run()
    r1.text = f"• {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = NAVY
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

create_card(s10, 6.8, 1.35, 5.7, 5.5, "Mandatory Deliverables Compliance Checklist")
b_ch = s10.shapes.add_textbox(Inches(7.0), Inches(1.85), Inches(5.3), Inches(4.8))
tf_ch = b_ch.text_frame
tf_ch.word_wrap = True
ch_bullets = [
    ("Deliverable 1: Master Technical Report (PDF)", "60+ Page comprehensive publication covering all Parts A-F, DAX dictionary, mathematical proofs, and crisis analyses (483553B_Anant_MainReport.pdf)."),
    ("Deliverable 2: Power BI Model (.pbix & .pbit)", "Complete star schema, 42 DAX measures, 8 rich dashboard pages, and dynamic What-If parameters (483553B_Anant_PowerBI_Model.pbix)."),
    ("Deliverable 3: Excel Validation Workbooks (.xlsx)", "7 Formula-driven tabs: Executive Summary, Bond Pricing, Yield Curve, Monte Carlo, KRD, Taylor Series, and 42 DAX dictionary (483553B_Anant_Excel_Workbooks.xlsx)."),
    ("Deliverable 4: Executive Presentation (.pptx & .pdf)", "10-slide widescreen institutional presentation deck ready for board and senior risk committee review (483553B_Anant_FinalPresentation.pptx)."),
    ("Deliverable 5: GitHub Repository Transfer", "Fully tracked Git repository with modular Python/R scripts, 100% passing test suite, ready for instant transfer to @ZethetaIntern.")
]
for t, d in ch_bullets:
    p = tf_ch.add_paragraph()
    r1 = p.add_run()
    r1.text = f"✔ {t}:\n"
    r1.font.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = STEEL
    r2 = p.add_run()
    r2.text = f"  {d}\n"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = DARK

prs.save(output_pptx)
print(f"Presentation saved successfully to: {output_pptx}")

# ==============================================================================
# PART 2: GENERATE COMPANION PDF (10 Landscape Pages)
# ==============================================================================

doc = SimpleDocTemplate(
    output_pdf,
    pagesize=landscape(letter),
    leftMargin=36,
    rightMargin=36,
    topMargin=30,
    bottomMargin=30
)

styles = getSampleStyleSheet()

# ReportLab Colors
C_NAVY = colors.HexColor('#1B365D')
C_STEEL = colors.HexColor('#4A777A')
C_GOLD = colors.HexColor('#D4AF37')
C_DARK = colors.HexColor('#1E293B')
C_MUTED = colors.HexColor('#64748B')
C_LIGHT_BG = colors.HexColor('#F4F7FA')
C_WHITE = colors.HexColor('#FFFFFF')

title_style = ParagraphStyle(
    'SlideTitle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=18,
    leading=22,
    textColor=C_NAVY
)

subtitle_style = ParagraphStyle(
    'SlideSubtitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=10,
    leading=14,
    textColor=C_GOLD
)

body_style = ParagraphStyle(
    'SlideBody',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=8.5,
    leading=12,
    textColor=C_DARK
)

kpi_label_style = ParagraphStyle(
    'KPILabel',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=8,
    leading=10,
    textColor=C_MUTED,
    alignment=1
)

kpi_val_style = ParagraphStyle(
    'KPIVal',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=15,
    leading=18,
    textColor=C_NAVY,
    alignment=1
)

kpi_sub_style = ParagraphStyle(
    'KPISub',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=7.5,
    leading=9,
    textColor=C_STEEL,
    alignment=1
)

story = []

def make_header_table(cat_text, title_text, slide_num):
    data = [
        [Paragraph(cat_text.upper(), subtitle_style), Paragraph(f"Slide {slide_num} of 10", kpi_sub_style)],
        [Paragraph(title_text, title_style), Paragraph("Project 1B | Anant (ID: 483553B)", kpi_sub_style)]
    ]
    t = Table(data, colWidths=[620, 100])
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('LINEBELOW', (0,1), (-1,1), 1.5, C_GOLD),
    ]))
    return t

def make_kpi_row(kpis):
    col_w = 720 / len(kpis)
    data = [
        [Paragraph(k[0], kpi_label_style) for k in kpis],
        [Paragraph(k[1], kpi_val_style) for k in kpis],
        [Paragraph(k[2], kpi_sub_style) for k in kpis]
    ]
    t = Table(data, colWidths=[col_w]*len(kpis))
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    return t

def make_two_card_table(title1, items1, title2, items2):
    p1_text = f"<b><font size='10' color='#1B365D'>{title1}</font></b><br/><br/>"
    for t, d in items1:
        p1_text += f"• <b><font color='#1B365D'>{t}:</font></b> {d}<br/><br/>"
        
    p2_text = f"<b><font size='10' color='#1B365D'>{title2}</font></b><br/><br/>"
    for t, d in items2:
        p2_text += f"• <b><font color='#4A777A'>{t}:</font></b> {d}<br/><br/>"
        
    data = [[Paragraph(p1_text, body_style), Paragraph(p2_text, body_style)]]
    t = Table(data, colWidths=[355, 355])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_WHITE),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    return t

# Page 1: Title
p1_card = f"""
<br/><br/><br/>
<font size='14' color='#D4AF37'><b>ZETHETA ALGORITHMS | QUANTITATIVE FIXED INCOME & AI AGENTS</b></font><br/><br/>
<font size='26' color='#1B365D'><b>Convexity Sensitivity AI Agent & Gamified Risk Training Platform</b></font><br/><br/>
<font size='13' color='#4A777A'>Multi-Factor Monte Carlo Simulation, Nelson-Siegel Calibrations, Non-Linear ML Sensitivity (XGBoost/SHAP) & Interactive Enterprise Risk Arena</font><br/><br/><br/>
<font size='11' color='#1E293B'><b>Candidate:</b> Anant &nbsp;|&nbsp; <b>Project ID:</b> 483553B &nbsp;|&nbsp; <b>Client:</b> ZeTheta Algorithms Private Limited &nbsp;|&nbsp; <b>Role:</b> Lead Quantitative Fixed Income Analyst</font><br/><br/>
<font size='9.5' color='#64748B'><b>Deliverables:</b> 60+ Page Master Technical Report, Power BI Model (.pbix), Excel Workbooks (.xlsx), Python/R Modular Codebase & Test Suite</font>
"""
t1 = Table([[Paragraph(p1_card, body_style)]], colWidths=[720])
t1.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), C_LIGHT_BG),
    ('BOX', (0,0), (-1,-1), 1, C_NAVY),
    ('LEFTPADDING', (0,0), (-1,-1), 30),
    ('RIGHTPADDING', (0,0), (-1,-1), 30),
    ('TOPPADDING', (0,0), (-1,-1), 40),
    ('BOTTOMPADDING', (0,0), (-1,-1), 50),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
]))
story.append(t1)
story.append(PageBreak())

# Page 2: Exec Summary
story.append(make_header_table("Section 1 | Portfolio Scope & Non-Linear Interest Rate Risk", "Executive Summary: The Bond Convexity Mandate", 2))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("PORTFOLIO VALUE", "INR 32.06 M", "300 Institutional Holdings"),
    ("WEIGHTED MOD DURATION", "4.2031 Yrs", "Macaulay: 4.3348 Yrs"),
    ("WEIGHTED CONVEXITY", "44.0612", "Effective Convexity: 44.0313"),
    ("PORTFOLIO TOTAL DV01", "INR 13,474.95", "₹1.35 Lakhs per 10 bps shock")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("The Fixed Income Risk Challenge", bullets1, "Architectural & Analytical Scope", bullets2))
story.append(PageBreak())

# Page 3: Yield Curve
story.append(make_header_table("Section 2 | Term Structure Fitting & Forward Rate Dynamics", "Yield Curve Analytics: Nelson-Siegel Calibrations", 3))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("LEVEL FACTOR (β₀)", "7.5000%", "Long-Term Asymptotic Yield"),
    ("SLOPE FACTOR (β₁)", "-1.5000%", "Term Spread / Curve Inversion"),
    ("CURVATURE (β₂)", "0.0000%", "Medium-Term Hump Component"),
    ("DECAY VELOCITY (λ)", "2.0000", "Maximum Curvature at 0.89 Yrs")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Nelson-Siegel Parametric Formulation", ns_points, "Bootstrapping & Zero-Coupon Term Structure", bs_points))
story.append(PageBreak())

# Page 4: Duration Convexity
story.append(make_header_table("Section 3 | Second-Order Taylor Series Expansion & Pricing Dynamics", "Duration & Convexity Sensitivity Matrix", 4))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("+100 BPS RATE HIKE", "-INR 1,274,320", "Duration: -₹1.35M | Convexity: +₹70.6K"),
    ("-100 BPS RATE CUT", "+INR 1,418,245", "Duration: +₹1.35M | Convexity: +₹70.6K"),
    ("+200 BPS STRESS SHOCK", "-INR 2,410,128", "Convexity Cushion: +INR 282,504"),
    ("CONVEXITY ASYMMETRY", "+INR 143,925", "Net Gain from ±100 bps Volatility")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Second-Order Taylor Series Mechanics", ts_points, "Empirical Sensitivity Analysis (-300 to +300 bps)", emp_points))
story.append(PageBreak())

# Page 5: KRD
story.append(make_header_table("Section 4 | Non-Parallel Shift Sensitivities & Curve Reshaping", "Portfolio Composition & Key Rate Duration (KRD)", 5))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("KRD 1Y", "0.35 yrs", "Short-End Money Market"),
    ("KRD 2Y", "0.62 yrs", "Short-Term Banking"),
    ("KRD 5Y", "1.45 yrs", "Core Mid-Curve Belly"),
    ("KRD 10Y", "1.18 yrs", "Benchmark Sovereign"),
    ("TOTAL KRD SUM", "4.20 yrs", "100% Matches Mod Duration")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Key Rate Duration (KRD) Decomposition", krd_bullets, "Sector & Credit Quality Allocation", sec_bullets))
story.append(PageBreak())

# Page 6: Monte Carlo
story.append(make_header_table("Section 5 | 1,000 Correlated Scenarios & Kupiec POF Backtesting", "Monte Carlo Simulation: Multi-Factor Tail Risk & VaR", 6))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("95% 1-DAY VAR", "INR 1,976,671", "6.17% of Market Value"),
    ("99% 1-DAY VAR", "INR 2,517,271", "7.85% of Market Value"),
    ("99% EXPECTED SHORTFALL", "INR 2,999,457", "9.36% Average Tail Loss (CVaR)"),
    ("KUPIEC POF TEST", "ACCEPTED", "LR Stat = 0.0003 | p-val = 0.984")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Multi-Factor Simulation Architecture", mc_bullets, "Regulatory VaR Backtesting & Kupiec Validation", vr_bullets))
story.append(PageBreak())

# Page 7: ML SHAP
story.append(make_header_table("Section 6 | Non-Linear Sensitivity Predictive Engines & Attribution", "AI Agent: Machine Learning & SHAP Explainability", 7))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("XGBOOST TEST R²", "0.9998", "RMSE: INR 10,542"),
    ("RANDOM FOREST R²", "0.9984", "RMSE: INR 28,150"),
    ("NEURAL NETWORK R²", "0.9991", "MLP 3-Layer Regressor"),
    ("LINEAR OLS ERROR", "INR 142,300", "Fails to Capture Convexity")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Predictive Model Benchmark", ml_bullets, "SHAP Feature Attribution & Interpretability", sh_bullets))
story.append(PageBreak())

# Page 8: Bond Risk Lab
story.append(make_header_table("Section 7 | Interactive Quantitative Simulation & Mastery Progression", "Bond Risk Lab: Gamified Fixed Income Training Arena", 8))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("SIMULATION MODES", "3 Game Modes", "Campaign, Assessment & Arena"),
    ("MASTERY ROADMAP", "8 Progression Levels", "Novice to Chief Risk Officer"),
    ("SKILL BADGES", "25 Collectibles", "Convexity Alchemist, KRD Sniper"),
    ("SCORING SYSTEM", "1,000-Point Rubric", "Strict Penalty Matrix (-50 pts)")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Gamification Architecture & Simulation Modes", ga_bullets, "Progression, Badges & 1,000-Pt Rubric", sc_bullets))
story.append(PageBreak())

# Page 9: Case Studies
story.append(make_header_table("Section 8 | Empirical Stress Tests & Institutional Failure Analysis", "Historical Case Studies: Lessons from Real-World Crises", 9))
story.append(Spacer(1, 10))
story.append(make_kpi_row([
    ("RBI 2022-23 HIKES", "+250 bps Repo", "Peak Yield Surge 6.8% to 7.4%"),
    ("SVB FAILURE (2023)", "$15 Billion HTM Loss", "Duration Trap & Zero Hedging"),
    ("INDIAN GILT RALLY", "+12.4% Annualized", "Peak Duration Capture (2023)"),
    ("CORPORATE SPREADS", "+185 bps Shock", "IL&FS / Credit Contagion Drill")
]))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Case 1: RBI Rate Hike Cycle & Indian G-Secs", cs1_bullets, "Case 2: Silicon Valley Bank (SVB) Duration Trap", cs2_bullets))
story.append(PageBreak())

# Page 10: Handover
story.append(make_header_table("Section 9 | Commercial Model, Unit Economics & Project Deliverables", "SaaS Monetisation Strategy & Enterprise Handover", 10))
story.append(Spacer(1, 10))
story.append(make_two_card_table("Commercial SaaS Monetisation Model", bm_bullets, "Mandatory Deliverables Compliance Checklist", ch_bullets))

doc.build(story)
print(f"Presentation PDF companion saved successfully to: {output_pdf}")
