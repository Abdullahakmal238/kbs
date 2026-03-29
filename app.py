import math
from datetime import datetime
from io import BytesIO

import streamlit as st
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

st.set_page_config(
    page_title="COVID Care Checker Pro",
    page_icon="🩺",
    layout="centered",
)

# ---------------------------------
# Fixed styles
# ---------------------------------
st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #eef6ff 0%, #f8fbff 100%) !important;
}

[data-testid="stAppViewContainer"] > .main {
    background: transparent !important;
}

section[data-testid="stSidebar"] {
    background: #f4f9ff;
}


.block-container {
    padding-top: 1.2rem !important;
    padding-bottom: 1.2rem !important;
}

.phone {
    max-width: 430px;
    margin: 0 auto;
    background: #ffffff;
    border-radius: 30px;
    padding: 16px 16px 90px 16px;
    box-shadow: 0 20px 50px rgba(17, 52, 88, 0.16);
    border: 1px solid #e3edf8;
    min-height: 88vh;
    position: relative;
}

.header {
    text-align: center;
    margin-top: 4px;
    margin-bottom: 10px;
}

.brand {
    font-size: 28px;
    font-weight: 800;
    color: #123b63;
    margin-bottom: 4px;
}

.sub {
    font-size: 13px;
    color: #66809a;
    line-height: 1.45;
}

.hero {
    background: linear-gradient(135deg, #1d72d8, #1557b0);
    color: white;
    border-radius: 22px;
    padding: 18px;
    margin: 14px 0 16px 0;
    box-shadow: 0 14px 28px rgba(21, 87, 176, 0.25);
}

.hero-title {
    font-size: 22px;
    font-weight: 800;
    margin-bottom: 6px;
}

.hero-text {
    font-size: 13px;
    opacity: 0.96;
    line-height: 1.5;
}

.warn {
    background: #fff4df;
    border: 1px solid #ffe3ad;
    color: #7a5a18;
    border-radius: 18px;
    padding: 12px 14px;
    font-size: 13px;
    line-height: 1.45;
    margin-bottom: 16px;
}

.step-title {
    font-size: 16px;
    font-weight: 800;
    color: #123b63;
    margin: 10px 0 8px 2px;
}

.step-sub {
    font-size: 12px;
    color: #6b839c;
    margin-bottom: 8px;
    margin-left: 2px;
}

.icon-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 10px;
}

.icon-card {
    background: #f7fbff;
    border: 1px solid #dbeafa;
    border-radius: 18px;
    padding: 12px;
}

.icon-card h4 {
    margin: 0 0 4px 0;
    color: #184c7f;
    font-size: 14px;
}

.icon-card p {
    margin: 0;
    color: #66809a;
    font-size: 12px;
    line-height: 1.4;
}

.result-card {
    border-radius: 22px;
    padding: 18px;
    color: white;
    margin-top: 10px;
    box-shadow: 0 16px 30px rgba(0,0,0,0.10);
}

.low-card {
    background: linear-gradient(135deg, #17a673, #0f7d57);
}

.urgent-card {
    background: linear-gradient(135deg, #f5a524, #d97706);
}

.emergency-card {
    background: linear-gradient(135deg, #ef4444, #b91c1c);
}

.result-title {
    font-size: 24px;
    font-weight: 800;
    margin-bottom: 4px;
}

.result-desc {
    font-size: 13px;
    opacity: 0.96;
    margin-bottom: 12px;
}

.metrics-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

.metric-box {
    flex: 1;
    min-width: 110px;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 16px;
    padding: 10px 12px;
}

.metric-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    opacity: 0.92;
}

.metric-value {
    font-size: 20px;
    font-weight: 800;
    margin-top: 3px;
}

.info-card {
    background: #f7fbff;
    border: 1px solid #dceaf8;
    border-radius: 18px;
    padding: 14px;
    margin-top: 14px;
}

.info-title {
    font-size: 14px;
    font-weight: 800;
    color: #123b63;
    margin-bottom: 8px;
}

.pill {
    display: inline-block;
    padding: 7px 10px;
    border-radius: 999px;
    background: #eaf4ff;
    border: 1px solid #d5e7fb;
    color: #174d80;
    font-size: 12px;
    font-weight: 700;
    margin: 4px 6px 0 0;
}

.vitals-card {
    background: linear-gradient(180deg, #fbfdff 0%, #f4f9ff 100%);
    border: 1px solid #dceaf8;
    border-radius: 18px;
    padding: 14px;
    margin-top: 10px;
}

.meter-wrap {
    margin-top: 12px;
    margin-bottom: 4px;
}

.meter-label {
    font-size: 13px;
    font-weight: 700;
    color: #123b63;
    margin-bottom: 6px;
}

.meter-bar {
    width: 100%;
    height: 16px;
    background: #e7eef7;
    border-radius: 999px;
    overflow: hidden;
    border: 1px solid #d3e1ef;
}

.meter-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.8s ease-in-out;
}

.meter-low {
    background: linear-gradient(90deg, #19a974, #12845c);
}

.meter-mid {
    background: linear-gradient(90deg, #f5a524, #d97706);
}

.meter-high {
    background: linear-gradient(90deg, #ef4444, #b91c1c);
}

.meter-scale {
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    color: #6f86a0;
    margin-top: 5px;
}

.bottom-nav {
    position: sticky;
    bottom: 10px;
    margin-top: 20px;
    background: rgba(255,255,255,0.96);
    border: 1px solid #e0ebf7;
    border-radius: 22px;
    padding: 10px 12px;
    box-shadow: 0 12px 24px rgba(15, 40, 70, 0.08);
    display: flex;
    justify-content: space-around;
    align-items: center;
}

.nav-item {
    text-align: center;
    color: #5f7b98;
    font-size: 11px;
    font-weight: 700;
}

.nav-active {
    color: #1557b0;
}

div.stButton > button {
    width: 100%;
    height: 3rem;
    border-radius: 15px;
    border: none;
    color: white;
    font-weight: 800;
    background: linear-gradient(90deg, #1d72d8, #1557b0);
}

div.stButton > button:hover {
    color: white;
    border: none;
}

.report-box {
    background: #f9fcff;
    border: 1px dashed #bed6ee;
    padding: 12px;
    border-radius: 16px;
    color: #34526f;
    font-size: 13px;
    line-height: 1.5;
}
label, .stNumberInput label, .stSelectbox label, .stSlider label {
    color: #123b63 !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

div[data-testid="stWidgetLabel"] label {
    color: #123b63 !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

div[data-testid="stWidgetLabel"] {
    color: #123b63 !important;
}
input, textarea {
    color: #ffffff !important;
    font-weight: 600 !important;
}

div[data-baseweb="select"] > div {
    color: #ffffff !important;
    font-weight: 600 !important;
}
/* Only style values inside text inputs */
input[type="text"], input[type="number"], textarea {
    color: #ffffff !important;
    font-weight: 600 !important;
}

/* Select box selected value */
div[data-baseweb="select"] > div {
    color: #ffffff !important;
    font-weight: 600 !important;
}

/* Card and markdown text should stay dark */
.info-card, .info-card *, .report-box, .report-box * {
    color: #22384d !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] div {
    color: #22384d !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# Session state
# ---------------------------------
if "step" not in st.session_state:
    st.session_state.step = 1

# ---------------------------------
# Helpers
# ---------------------------------
def calc_bmi(weight_kg: float, height_cm: float):
    if height_cm <= 0:
        return None, "Unknown"
    bmi = weight_kg / ((height_cm / 100) ** 2)
    if bmi < 18.5:
        cat = "Underweight"
    elif bmi < 25:
        cat = "Normal"
    elif bmi < 30:
        cat = "Overweight"
    else:
        cat = "Obesity"
    return round(bmi, 1), cat


def assess_patient(data):
    score = 0
    reasons = []
    triage = "Low"

    if data["trouble_breathing"] == "Yes":
        triage = "Emergency"
        reasons.append("Trouble breathing")
    if data["chest_pain"] == "Yes":
        triage = "Emergency"
        reasons.append("Chest pain")
    if data["confusion"] == "Yes":
        triage = "Emergency"
        reasons.append("Confusion")
    if data["blue_lips"] == "Yes":
        triage = "Emergency"
        reasons.append("Blue lips or pale skin")
    if data["spo2"] < 90:
        triage = "Emergency"
        reasons.append("SpO2 below 90%")

    if data["fever"] == "Yes":
        score += 2
        reasons.append("Fever")
    if data["cough"] == "Yes":
        score += 2
        reasons.append("Cough")
    if data["sore_throat"] == "Yes":
        score += 1
        reasons.append("Sore throat")
    if data["fatigue"] == "Yes":
        score += 1
        reasons.append("Fatigue")
    if data["headache"] == "Yes":
        score += 1
        reasons.append("Headache")
    if data["loss_smell"] == "Yes":
        score += 3
        reasons.append("Loss of smell/taste")
    if data["exposure"] == "Yes":
        score += 3
        reasons.append("Recent exposure")

    if 90 <= data["spo2"] <= 94 and triage != "Emergency":
        triage = "Urgent"
        reasons.append("SpO2 between 90% and 94%")

    if data["temperature"] >= 38.0:
        score += 2
        reasons.append("High body temperature")
    elif 37.5 <= data["temperature"] < 38.0:
        score += 1
        reasons.append("Mild fever range")

    if data["heart_rate"] >= 120 and triage != "Emergency":
        triage = "Urgent"
        reasons.append("Heart rate is high")

    if data["resp_rate"] >= 24 and triage != "Emergency":
        triage = "Urgent"
        reasons.append("Breathing rate is elevated")

    risk_count = 0
    if data["age"] >= 60:
        risk_count += 1
        reasons.append("Age 60+")
    if data["diabetes"] == "Yes":
        risk_count += 1
        reasons.append("Diabetes")
    if data["heart_disease"] == "Yes":
        risk_count += 1
        reasons.append("Heart disease")
    if data["lung_disease"] == "Yes":
        risk_count += 1
        reasons.append("Lung disease")
    if data["bmi"] is not None and data["bmi"] >= 30:
        risk_count += 1
        reasons.append("High BMI")

    if triage != "Emergency":
        if score >= 7:
            result = "High likelihood"
        elif score >= 4:
            result = "Moderate likelihood"
        else:
            result = "Low likelihood"

        if risk_count >= 2 and triage == "Low":
            triage = "Urgent"
            reasons.append("Multiple risk factors")
        elif score >= 7 and triage == "Low":
            triage = "Urgent"
    else:
        result = "Severe warning signs"

    if triage == "Emergency":
        severity_percent = min(100, max(85, score * 10 + 20))
    elif triage == "Urgent":
        severity_percent = min(84, max(45, score * 8 + 20))
    else:
        severity_percent = min(44, max(10, score * 6))

    if triage == "Emergency":
        guidance = [
            "Seek emergency medical care immediately.",
            "Do not stay at home if breathing is difficult or symptoms are worsening.",
            "Call local emergency services if needed."
        ]
    elif triage == "Urgent":
        guidance = [
            "Contact a doctor or urgent care soon.",
            "Monitor oxygen and symptoms closely.",
            "Get tested if available.",
            "Seek emergency help if breathing worsens or confusion develops."
        ]
    else:
        guidance = [
            "Rest and monitor symptoms.",
            "Stay hydrated and reduce contact with others if unwell.",
            "Consider testing if symptoms continue or exposure occurred.",
            "Get medical help if symptoms worsen."
        ]

    return result, triage, score, reasons, guidance, severity_percent


def render_result_card(result, triage, score):
    if triage == "Emergency":
        cls = "emergency-card"
        icon = "🚨"
        desc = "Emergency warning signs detected"
    elif triage == "Urgent":
        cls = "urgent-card"
        icon = "⚠️"
        desc = "Prompt medical review recommended"
    else:
        cls = "low-card"
        icon = "✅"
        desc = "Low immediate risk based on current symptoms"

    st.markdown(f"""
    <div class="result-card {cls}">
        <div class="result-title">{icon} {triage}</div>
        <div class="result-desc">{desc}</div>
        <div class="metrics-row">
            <div class="metric-box">
                <div class="metric-label">Assessment</div>
                <div class="metric-value">{result}</div>
            </div>
            <div class="metric-box">
                <div class="metric-label">Score</div>
                <div class="metric-value">{score}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_severity_meter(percent, triage):
    if triage == "Emergency":
        cls = "meter-high"
    elif triage == "Urgent":
        cls = "meter-mid"
    else:
        cls = "meter-low"

    st.markdown(f"""
    <div class="meter-wrap">
        <div class="meter-label">Severity Meter</div>
        <div class="meter-bar">
            <div class="meter-fill {cls}" style="width:{percent}%;"></div>
        </div>
        <div class="meter-scale">
            <span>Low</span>
            <span>Moderate</span>
            <span>High</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def generate_pdf(patient, bmi, bmi_cat, result, triage, score, reasons, guidance, severity_percent):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Title"],
        fontSize=20,
        textColor=colors.HexColor("#123b63"),
        alignment=TA_CENTER,
        spaceAfter=10,
    )
    sub_style = ParagraphStyle(
        "SubCustom",
        parent=styles["Normal"],
        fontSize=9,
        textColor=colors.HexColor("#5f7b98"),
        alignment=TA_CENTER,
        spaceAfter=14,
    )
    section_style = ParagraphStyle(
        "SectionCustom",
        parent=styles["Heading2"],
        fontSize=12,
        textColor=colors.HexColor("#1557b0"),
        spaceBefore=8,
        spaceAfter=6,
    )
    normal_style = ParagraphStyle(
        "NormalCustom",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#22384d"),
    )

    story = []

    story.append(Paragraph("COVID CARE CHECKER REPORT", title_style))
    story.append(Paragraph("Hospital-style screening summary", sub_style))

    triage_color = {
        "Low": "#17a673",
        "Urgent": "#f59e0b",
        "Emergency": "#ef4444",
    }.get(triage, "#1557b0")

    summary_table = Table([
        ["Assessment", result],
        ["Triage Level", triage],
        ["Symptom Score", str(score)],
        ["Severity Meter", f"{severity_percent}%"],
        ["Generated", datetime.now().strftime("%Y-%m-%d %H:%M")],
    ], colWidths=[150, 320])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eaf4ff")),
        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#22384d")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cfe0f2")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#f9fcff"), colors.white]),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(summary_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Patient Summary", section_style))
    patient_table = Table([
        ["Age", str(patient["age"])],
        ["Exposure", patient["exposure"]],
        ["Height", f'{patient["height_cm"]} cm'],
        ["Weight", f'{patient["weight_kg"]} kg'],
        ["BMI", f'{bmi if bmi is not None else "N/A"} ({bmi_cat})'],
        ["Temperature", f'{patient["temperature"]} °C'],
        ["Heart Rate", f'{patient["heart_rate"]} bpm'],
        ["Respiratory Rate", f'{patient["resp_rate"]} /min'],
        ["Oxygen Saturation", f'{patient["spo2"]} %'],
    ], colWidths=[150, 320])
    patient_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d8e6f4")),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.HexColor("#f7fbff"), colors.white]),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(patient_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Symptoms and Warning Signs", section_style))
    symptom_lines = [
        f"Fever: {patient['fever']}",
        f"Cough: {patient['cough']}",
        f"Sore throat: {patient['sore_throat']}",
        f"Fatigue: {patient['fatigue']}",
        f"Headache: {patient['headache']}",
        f"Loss of smell/taste: {patient['loss_smell']}",
        f"Trouble breathing: {patient['trouble_breathing']}",
        f"Chest pain: {patient['chest_pain']}",
        f"Confusion: {patient['confusion']}",
        f"Blue lips/pale skin: {patient['blue_lips']}",
    ]
    for line in symptom_lines:
        story.append(Paragraph(f"• {line}", normal_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Risk Factors", section_style))
    risk_lines = [
        f"Diabetes: {patient['diabetes']}",
        f"Heart disease: {patient['heart_disease']}",
        f"Lung disease: {patient['lung_disease']}",
    ]
    for line in risk_lines:
        story.append(Paragraph(f"• {line}", normal_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Detected Factors", section_style))
    unique_reasons = list(dict.fromkeys(reasons)) if reasons else ["No important factors detected"]
    for item in unique_reasons:
        story.append(Paragraph(f"• {item}", normal_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Guidance", section_style))
    for item in guidance:
        story.append(Paragraph(f"• {item}", normal_style))
    story.append(Spacer(1, 14))

    disclaimer = Table(
        [[Paragraph(
            "<b>Disclaimer:</b> This screening tool does not confirm a diagnosis and is not a replacement for a doctor or emergency services. Seek urgent help for severe symptoms.",
            normal_style
        )]],
        colWidths=[470]
    )
    disclaimer.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fff4df")),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#ffe3ad")),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(disclaimer)

    doc.build(story)
    buffer.seek(0)
    return buffer


# ---------------------------------
# Defaults
# ---------------------------------
age = st.session_state.get("age", 30)
fever = st.session_state.get("fever", "No")
cough = st.session_state.get("cough", "No")
sore_throat = st.session_state.get("sore_throat", "No")
fatigue = st.session_state.get("fatigue", "No")
headache = st.session_state.get("headache", "No")
loss_smell = st.session_state.get("loss_smell", "No")
exposure = st.session_state.get("exposure", "No")
trouble_breathing = st.session_state.get("trouble_breathing", "No")
chest_pain = st.session_state.get("chest_pain", "No")
confusion = st.session_state.get("confusion", "No")
blue_lips = st.session_state.get("blue_lips", "No")
diabetes = st.session_state.get("diabetes", "No")
heart_disease = st.session_state.get("heart_disease", "No")
lung_disease = st.session_state.get("lung_disease", "No")
spo2 = st.session_state.get("spo2", 98)
temperature = st.session_state.get("temperature", 37.0)
heart_rate = st.session_state.get("heart_rate", 82)
resp_rate = st.session_state.get("resp_rate", 18)
weight_kg = st.session_state.get("weight_kg", 70.0)
height_cm = st.session_state.get("height_cm", 170.0)

# ---------------------------------
# App wrapper
# ---------------------------------
st.markdown('<div class="phone">', unsafe_allow_html=True)

st.markdown("""
<div class="header">
    <div class="brand">🩺 Care Checker Pro</div>
    <div class="sub">Mobile-style symptom triage with vitals, BMI, and hospital-style PDF report.</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-title">Quick Health Screening</div>
    <div class="hero-text">
        Answer questions about symptoms, warning signs, BMI, and vital signs.
        The app estimates severity and gives next-step guidance.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""

""", unsafe_allow_html=True)

progress = int((st.session_state.step / 5) * 100)
st.progress(progress, text=f"Step {st.session_state.step} of 5")

# ---------------------------------
# Step 1
# ---------------------------------
if st.session_state.step == 1:
    st.markdown('<div class="step-title">Step 1 · Basic details</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-sub">Start with age and possible exposure.</div>', unsafe_allow_html=True)

    age = st.number_input("Age", min_value=0, max_value=120, value=age)
    exposure = st.selectbox("Recent COVID exposure", ["No", "Yes"], index=0 if exposure == "No" else 1)

    st.session_state.age = age
    st.session_state.exposure = exposure

    st.button("Next", on_click=lambda: st.session_state.update(step=2))

# ---------------------------------
# Step 2
# ---------------------------------
elif st.session_state.step == 2:
    st.markdown('<div class="step-title">Step 2 · Main symptoms</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-sub">Tell us about common symptoms.</div>', unsafe_allow_html=True)

    fever = st.selectbox("Fever", ["No", "Yes"], index=0 if fever == "No" else 1)
    cough = st.selectbox("Cough", ["No", "Yes"], index=0 if cough == "No" else 1)
    sore_throat = st.selectbox("Sore throat", ["No", "Yes"], index=0 if sore_throat == "No" else 1)
    fatigue = st.selectbox("Fatigue", ["No", "Yes"], index=0 if fatigue == "No" else 1)
    headache = st.selectbox("Headache", ["No", "Yes"], index=0 if headache == "No" else 1)
    loss_smell = st.selectbox("Loss of smell / taste", ["No", "Yes"], index=0 if loss_smell == "No" else 1)

    st.session_state.fever = fever
    st.session_state.cough = cough
    st.session_state.sore_throat = sore_throat
    st.session_state.fatigue = fatigue
    st.session_state.headache = headache
    st.session_state.loss_smell = loss_smell

    c1, c2 = st.columns(2)
    with c1:
        st.button("Back", on_click=lambda: st.session_state.update(step=1))
    with c2:
        st.button("Next", on_click=lambda: st.session_state.update(step=3))

# ---------------------------------
# Step 3
# ---------------------------------
elif st.session_state.step == 3:
    st.markdown('<div class="step-title">Step 3 · Warning signs</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-sub">These answers affect urgency the most.</div>', unsafe_allow_html=True)

    trouble_breathing = st.selectbox("Trouble breathing", ["No", "Yes"], index=0 if trouble_breathing == "No" else 1)
    chest_pain = st.selectbox("Chest pain", ["No", "Yes"], index=0 if chest_pain == "No" else 1)
    confusion = st.selectbox("Confusion", ["No", "Yes"], index=0 if confusion == "No" else 1)
    blue_lips = st.selectbox("Blue lips / pale skin", ["No", "Yes"], index=0 if blue_lips == "No" else 1)
    spo2 = st.slider("Oxygen level (SpO2 %)", 70, 100, int(spo2))

    st.session_state.trouble_breathing = trouble_breathing
    st.session_state.chest_pain = chest_pain
    st.session_state.confusion = confusion
    st.session_state.blue_lips = blue_lips
    st.session_state.spo2 = spo2

    c1, c2 = st.columns(2)
    with c1:
        st.button("Back", on_click=lambda: st.session_state.update(step=2))
    with c2:
        st.button("Next", on_click=lambda: st.session_state.update(step=4))

# ---------------------------------
# Step 4
# ---------------------------------
elif st.session_state.step == 4:
    st.markdown('<div class="step-title">Step 4 · BMI and vitals</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-sub">Add body measurements and basic vital signs.</div>', unsafe_allow_html=True)

    height_cm = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=float(height_cm), step=1.0)
    weight_kg = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0, value=float(weight_kg), step=1.0)
    temperature = st.number_input("Body temperature (°C)", min_value=34.0, max_value=43.0, value=float(temperature), step=0.1)
    heart_rate = st.number_input("Heart rate (bpm)", min_value=30, max_value=220, value=int(heart_rate), step=1)
    resp_rate = st.number_input("Respiratory rate (/min)", min_value=5, max_value=60, value=int(resp_rate), step=1)

    bmi, bmi_cat = calc_bmi(weight_kg, height_cm)
    st.markdown(f"""
    <div class="vitals-card">
        <div class="info-title">BMI Preview</div>
        <div><b>BMI:</b> {bmi if bmi is not None else 'N/A'}</div>
        <div><b>Category:</b> {bmi_cat}</div>
    </div>
    """, unsafe_allow_html=True)

    st.session_state.height_cm = height_cm
    st.session_state.weight_kg = weight_kg
    st.session_state.temperature = temperature
    st.session_state.heart_rate = heart_rate
    st.session_state.resp_rate = resp_rate

    c1, c2 = st.columns(2)
    with c1:
        st.button("Back", on_click=lambda: st.session_state.update(step=3))
    with c2:
        st.button("Next", on_click=lambda: st.session_state.update(step=5))

# ---------------------------------
# Step 5
# ---------------------------------
elif st.session_state.step == 5:
    st.markdown('<div class="step-title">Step 5 · Risk factors and result</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-sub">Complete the assessment and generate your report.</div>', unsafe_allow_html=True)

    diabetes = st.selectbox("Diabetes", ["No", "Yes"], index=0 if diabetes == "No" else 1)
    heart_disease = st.selectbox("Heart disease", ["No", "Yes"], index=0 if heart_disease == "No" else 1)
    lung_disease = st.selectbox("Lung disease", ["No", "Yes"], index=0 if lung_disease == "No" else 1)

    st.session_state.diabetes = diabetes
    st.session_state.heart_disease = heart_disease
    st.session_state.lung_disease = lung_disease

    c1, c2 = st.columns(2)
    with c1:
        st.button("Back", on_click=lambda: st.session_state.update(step=4))
    with c2:
        run = st.button("Get Result")

    if run:
        bmi, bmi_cat = calc_bmi(st.session_state.weight_kg, st.session_state.height_cm)

        patient = {
            "age": st.session_state.age,
            "exposure": st.session_state.exposure,
            "fever": st.session_state.fever,
            "cough": st.session_state.cough,
            "sore_throat": st.session_state.sore_throat,
            "fatigue": st.session_state.fatigue,
            "headache": st.session_state.headache,
            "loss_smell": st.session_state.loss_smell,
            "trouble_breathing": st.session_state.trouble_breathing,
            "chest_pain": st.session_state.chest_pain,
            "confusion": st.session_state.confusion,
            "blue_lips": st.session_state.blue_lips,
            "diabetes": st.session_state.diabetes,
            "heart_disease": st.session_state.heart_disease,
            "lung_disease": st.session_state.lung_disease,
            "spo2": st.session_state.spo2,
            "temperature": st.session_state.temperature,
            "heart_rate": st.session_state.heart_rate,
            "resp_rate": st.session_state.resp_rate,
            "height_cm": st.session_state.height_cm,
            "weight_kg": st.session_state.weight_kg,
            "bmi": bmi,
        }

        result, triage, score, reasons, guidance, severity_percent = assess_patient(patient)

        st.markdown('<div class="step-title">Your result</div>', unsafe_allow_html=True)
        render_result_card(result, triage, score)
        render_severity_meter(severity_percent, triage)

        st.markdown('<div class="info-card"><div class="info-title">Detected factors</div>', unsafe_allow_html=True)
        uniq = []
        for item in reasons:
            if item not in uniq:
                uniq.append(item)
        if uniq:
            for item in uniq:
                st.markdown(f'<span class="pill">{item}</span>', unsafe_allow_html=True)
        else:
            st.write("No important factors detected.")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="info-card"><div class="info-title">Guidance</div>', unsafe_allow_html=True)
        for item in guidance:
            st.write(f"• {item}")
        st.markdown('</div>', unsafe_allow_html=True)

        pdf_file = generate_pdf(
            patient=patient,
            bmi=bmi,
            bmi_cat=bmi_cat,
            result=result,
            triage=triage,
            score=score,
            reasons=reasons,
            guidance=guidance,
            severity_percent=severity_percent,
        )

        st.markdown('<div class="info-card"><div class="info-title">Download Report</div>', unsafe_allow_html=True)
        st.markdown('<div class="report-box">Download a hospital-style PDF summary of the assessment.</div>', unsafe_allow_html=True)
        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_file,
            file_name="covid_care_checker_report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)

        if st.button("Start New Check"):
            keys = [
                "age", "fever", "cough", "sore_throat", "fatigue", "headache",
                "loss_smell", "exposure", "trouble_breathing", "chest_pain",
                "confusion", "blue_lips", "diabetes", "heart_disease",
                "lung_disease", "spo2", "temperature", "heart_rate",
                "resp_rate", "weight_kg", "height_cm"
            ]
            for k in keys:
                if k in st.session_state:
                    del st.session_state[k]
            st.session_state.step = 1
            st.rerun()

# ---------------------------------
# Bottom nav
# ---------------------------------
active = st.session_state.step
labels = [
    ("🏠", "Start", 1),
    ("📝", "Symptoms", 2),
    ("🚨", "Warnings", 3),
    ("❤️", "Vitals", 4),
    ("📊", "Result", 5),
]

nav_html = '<div class="bottom-nav">'
for icon, text, idx in labels:
    cls = "nav-item nav-active" if active == idx else "nav-item"
    nav_html += f'<div class="{cls}">{icon}<br>{text}</div>'
nav_html += '</div>'

st.markdown(nav_html, unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)