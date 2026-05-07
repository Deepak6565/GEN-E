import streamlit as st
import os
import json
import csv
import io
from datetime import datetime

st.set_page_config(page_title="Gen-E | Healthcare Assistant", page_icon="🏥", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

    /* Main background */
    .stApp {
        background: linear-gradient(180deg, #0b1f2a 0%, #0f2d3a 55%, #123043 100%);
        background-image:
            radial-gradient(circle at 18% 20%, rgba(45, 212, 191, 0.18), transparent 45%),
            radial-gradient(circle at 82% 8%, rgba(59, 130, 246, 0.15), transparent 40%),
            radial-gradient(circle at 12% 85%, rgba(16, 185, 129, 0.16), transparent 42%);
    }

    body, .stApp, .stMarkdown, .stTextInput, .stSelectbox, .stMultiSelect, .stButton > button {
        font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif;
    }
    
    /* Block container */
    .block-container {
        max-width: 1200px;
        margin: 0 auto;
        padding: clamp(1rem, 2vw, 2rem);
    }
    
    /* Header styling */
    .buddy-header {
        background: linear-gradient(135deg, #0ea5e9 0%, #14b8a6 45%, #22c55e 100%);
        padding: clamp(28px, 4vw, 60px) clamp(22px, 4vw, 50px);
        border-radius: 32px;
        text-align: center;
        margin: 20px auto;
        max-width: min(95%, 1100px);
        box-shadow: 0 20px 60px rgba(14, 165, 233, 0.35), 0 0 80px rgba(34, 197, 94, 0.2);
        animation: slideDown 0.8s ease-out;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        cursor: pointer;
        border: 1px solid rgba(200, 150, 255, 0.2);
        backdrop-filter: blur(10px);
        position: relative;
        overflow: hidden;
    }
    
    .buddy-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: radial-gradient(circle at 20% 50%, rgba(255, 255, 255, 0.1) 0%, transparent 50%),
                    radial-gradient(circle at 80% 80%, rgba(255, 255, 255, 0.05) 0%, transparent 50%);
        pointer-events: none;
        z-index: 0;
    }
    
    .buddy-header > * {
        position: relative;
        z-index: 1;
    }
    
    .buddy-header:hover {
        transform: translateY(-12px) scale(1.03);
        box-shadow: 0 30px 80px rgba(102, 126, 234, 0.6), 0 0 100px rgba(168, 85, 247, 0.4);
    }
    
    .buddy-header:hover h1 {
        text-shadow: 0 6px 20px rgba(0, 0, 0, 0.4), 0 0 30px rgba(255, 255, 255, 0.3);
        transform: scale(1.05);
    }
    
    .buddy-header h1 {
        color: white;
        font-size: clamp(2rem, 4vw, 3.5rem);
        font-weight: 800;
        margin: 0;
        text-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        letter-spacing: 1px;
        transition: transform 0.3s ease;
    }
    
    .buddy-header p {
        color: #f3e8ff;
        font-size: clamp(1rem, 2.2vw, 1.3rem);
        margin: 16px 0 0 0;
        font-weight: 500;
        letter-spacing: 0.5px;
    }

    .buddy-header .sub-text {
        color: #e9d5ff;
        font-size: clamp(0.9rem, 1.6vw, 1rem);
        margin: 12px 0 0 0;
        font-weight: 400;
    }

    .feature-badge {
        display: inline-block;
        background: rgba(14, 165, 233, 0.25);
        color: #e0f2fe;
        padding: 8px 16px;
        border-radius: 24px;
        font-size: clamp(0.8rem, 1.4vw, 0.95rem);
        font-weight: 600;
        margin: 12px 8px 0 8px;
        border: 1.5px solid rgba(45, 212, 191, 0.45);
        backdrop-filter: blur(5px);
        transition: all 0.3s ease;
    }

    .feature-badge:hover {
        background: rgba(34, 197, 94, 0.3);
        border-color: rgba(34, 197, 94, 0.6);
        transform: translateY(-2px);
    }

    /* Section titles */
    .section-title {
        font-size: clamp(1.3rem, 2.4vw, 1.65rem);
        font-weight: 700;
        margin: 28px 0 18px 0;
        color: #f8fafc;
        letter-spacing: 0.3px;
    }

    .signal-kicker {
        text-transform: uppercase;
        letter-spacing: 1.4px;
        font-size: 12px;
        color: #94a3b8;
        margin: 4px 0 10px 0;
    }

    .signal-panel {
        background: #f8fafc;
        border-radius: 24px;
        padding: clamp(18px, 3vw, 32px);
        border: 1px solid rgba(148, 163, 184, 0.35);
        box-shadow: 0 18px 40px rgba(15, 23, 42, 0.18);
        color: #0f172a;
    }

    .signal-panel label {
        font-size: clamp(0.95rem, 1.8vw, 1.1rem) !important;
        color: #0f172a !important;
        font-weight: 600 !important;
    }

    .signal-card {
        background: #ffffff;
        border-radius: 18px;
        padding: 18px;
        border: 1px solid rgba(148, 163, 184, 0.35);
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.18);
        margin-top: 12px;
    }

    .signal-panel h2, .signal-panel h3, .signal-panel h4,
    .signal-panel p, .signal-panel li, .signal-panel span {
        color: #0f172a !important;
    }

    .signal-panel .muted {
        color: #334155 !important;
    }

    .signal-panel .stMarkdown p,
    .signal-panel .stMarkdown li,
    .signal-panel .stMarkdown strong {
        color: #0f172a !important;
    }

    .signal-panel [data-testid="stMetricValue"],
    .signal-panel [data-testid="stMetricLabel"] {
        color: #0f172a !important;
    }

    .signal-panel [data-baseweb="slider"] {
        background: #ffffff !important;
        border-radius: 12px;
        padding: 8px 12px;
        border: 1px solid rgba(100, 116, 139, 0.2);
    }

    .muted {
        color: #cbd5e1;
        font-size: clamp(0.95rem, 1.7vw, 1.1rem);
        margin-bottom: 24px;
        line-height: 1.9;
    }

    /* Form elements */
    .stSelectbox label, .stMultiSelect label {
        color: #f1f5f9 !important;
        font-size: 16px !important;
        font-weight: 600 !important;
    }

    /* Hide default labels when using custom styled ones */
    .stSelectbox > label[data-testid="stWidgetLabel"],
    .stMultiSelect > label[data-testid="stWidgetLabel"] {
        display: none !important;
    }

    /* Input styling */
    [data-baseweb="select"] {
        background: #1e293b !important;
        border: 1px solid #475569 !important;
        border-radius: 10px !important;
    }

    [data-baseweb="select"] > div {
        background: #1e293b !important;
        color: #f1f5f9 !important;
        font-size: 16px !important;
    }

    /* Multiselect styling */
    [data-baseweb="tag"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
    }

    [data-baseweb="popover"] {
        background: #1e293b !important;
    }

    [role="option"] {
        background: #1e293b !important;
        color: #f1f5f9 !important;
        font-size: 15px !important;
    }

    [role="option"]:hover {
        background: #334155 !important;
    }

    /* Clean column styling - remove all visible containers */
    [data-testid="column"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
    }

    .stColumn {
        border: none !important;
        background: transparent !important;
        box-shadow: none !important;
    }

    [data-testid="stVerticalBlock"] > [style*="flex-direction: column;"] > [data-testid="stVerticalBlock"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }

    [data-testid="stHorizontalBlock"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Hide empty containers and divs */
    div[data-testid="column"] > div[data-testid="stVerticalBlock"]:empty {
        display: none !important;
    }
    
    div:empty {
        display: none !important;
    }

    /* Result section */
    .result-section {
        background: transparent;
        padding: 0;
        margin: 30px 0;
    }

    .result-title {
        font-size: clamp(1.6rem, 3vw, 2rem);
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 24px;
        letter-spacing: 0.3px;
    }

    .result-badge {
        display: inline-block;
        padding: clamp(12px, 2vw, 20px) clamp(18px, 3vw, 36px);
        border-radius: 14px;
        font-size: clamp(1rem, 2vw, 1.35rem);
        font-weight: 700;
        color: white;
        margin: 14px 0 24px 0;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.4);
    }

    .result-badge-green { 
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    }
    .result-badge-yellow { 
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    }
    .result-badge-red { 
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
    }

    .result-text {
        font-size: clamp(1rem, 1.8vw, 1.2rem);
        color: #e2e8f0;
        line-height: 2;
        margin: 18px 0;
    }

    .result-steps {
        font-size: clamp(0.95rem, 1.7vw, 1.1rem);
        color: #e2e8f0;
        line-height: 2.2;
        margin: 18px 0;
        padding-left: 24px;
    }

    .result-steps li {
        margin: 18px 0;
        font-size: clamp(0.95rem, 1.7vw, 1.1rem);
        color: #e2e8f0;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: clamp(10px, 2vw, 16px) clamp(16px, 3vw, 28px);
        font-weight: 700;
        font-size: clamp(0.9rem, 1.6vw, 1rem);
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background: transparent;
        border-bottom: 2px solid #334155;
    }

    .stTabs [data-baseweb="tab"] {
        color: #94a3b8;
        font-weight: 600;
        font-size: 16px;
    }

    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        color: #a78bfa;
        border-bottom-color: #a78bfa;
    }

    .stTabs [data-baseweb="tab-panel"] {
        background: linear-gradient(145deg, #1e293b, #334155);
        border: 1px solid #475569;
        border-radius: 14px;
        padding: clamp(16px, 3vw, 28px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        margin-top: 16px;
    }

    @media (max-width: 900px) {
        .buddy-header {
            margin: 12px auto;
        }

        .feature-badge {
            margin: 8px 6px 0 6px;
        }

        .result-steps {
            padding-left: 18px;
        }
    }

    @media (max-width: 600px) {
        .block-container {
            padding: 1rem;
        }

        .buddy-header {
            border-radius: 20px;
        }

        .signal-panel {
            border-radius: 18px;
        }

        [data-testid="stHorizontalBlock"] {
            flex-direction: column !important;
            gap: 18px !important;
        }

        .signal-panel [data-baseweb="slider"] {
            padding: 14px 14px;
        }

        .stButton > button {
            width: 100%;
            min-height: 48px;
            font-size: 1rem;
        }

        [data-baseweb="slider"] [role="slider"] {
            height: 28px;
            width: 28px;
        }
    }

    /* Text colors */
    h1, h2, h3, h4, h5, h6 {
        color: #f1f5f9 !important;
    }
    
    p, li, span {
        color: #cbd5e1 !important;
    }
    
    .stMarkdown p, .stMarkdown li {
        line-height: 1.9;
        color: #e2e8f0;
        font-size: 17px;
    }

    .stMarkdown strong {
        color: #f1f5f9;
        font-weight: 700;
    }

    .stMarkdown h4 {
        color: #f1f5f9;
        font-weight: 700;
    }

    /* Divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #475569, transparent);
        margin: 30px 0;
    }

    /* Animations */
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

def get_signals_store_path():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    store_dir = os.path.join(base_dir, "documents")
    os.makedirs(store_dir, exist_ok=True)
    return os.path.join(store_dir, "health_signals.json")

def load_signals_store():
    path = get_signals_store_path()
    if not os.path.exists(path):
        return {"baseline": None, "history": []}
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not isinstance(data, dict):
                return {"baseline": None, "history": []}
            data.setdefault("baseline", None)
            data.setdefault("history", [])
            return data
    except Exception:
        return {"baseline": None, "history": []}

def save_signals_store(data):
    path = get_signals_store_path()
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=True, indent=2)

def build_readiness_snapshot(score, label, sleep_hours, steps, hydration, resting_hr, stress, activity_minutes):
    return {
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "score": score,
        "label": label,
        "sleep_hours": sleep_hours,
        "steps": steps,
        "hydration": hydration,
        "resting_hr": resting_hr,
        "stress": stress,
        "activity_minutes": activity_minutes,
    }

def snapshot_to_csv(snapshot):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["metric", "value"])
    for key in [
        "created_at",
        "score",
        "label",
        "sleep_hours",
        "steps",
        "hydration",
        "resting_hr",
        "stress",
        "activity_minutes",
    ]:
        writer.writerow([key, snapshot.get(key, "")])
    return output.getvalue()

st.markdown("""
<div class="buddy-header">
    <h1>🏥 Healthcare Assistant</h1>
    <p>Smart Health Guidance & Symptom Checking</p>
    <div class="sub-text">Safe, Evidence-Based Wellness Support</div>
    <div>
        <span class="feature-badge">General Guidance</span>
        <span class="feature-badge">Not a Diagnosis</span>
        <span class="feature-badge">Emergency Support</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

action_cols = st.columns(2)
with action_cols[0]:
    action_self = st.button("Self-care", use_container_width=True)
with action_cols[1]:
    action_emergency = st.button("Emergency", use_container_width=True)


left, right = st.columns([1.2, 1], gap="large")

with left:
    st.markdown("<div class='section-title'>⚕️ Quick Triage Check</div>", unsafe_allow_html=True)
    st.markdown("<div class='muted'>Answer a few questions to get a safe next-step suggestion.</div>", unsafe_allow_html=True)

    st.markdown("<br><div class='section-title'>Age Group</div>", unsafe_allow_html=True)
    age_group = st.selectbox(
        "Age group",
        ["Under 12", "12-17", "18-64", "65+"],
        index=2,
        label_visibility="collapsed"
    )

    st.markdown("<div class='section-title'>Symptom Duration</div>", unsafe_allow_html=True)
    duration = st.selectbox(
        "How long have symptoms been present?",
        ["Less than 24 hours", "1-3 days", "4-7 days", "More than 7 days"],
        index=1,
        label_visibility="collapsed"
    )

    st.markdown("<div class='section-title'>Symptoms</div>", unsafe_allow_html=True)
    symptoms = st.multiselect(
        "Select any symptoms you currently have",
        [
            "Severe chest pain",
            "Trouble breathing",
            "Fainting or loss of consciousness",
            "Severe bleeding",
            "High fever (over 103 F / 39.4 C)",
            "Persistent vomiting",
            "Severe headache with stiff neck",
            "Sudden weakness or numbness on one side",
            "Confusion or disorientation",
            "Moderate pain",
            "Mild fever",
            "Cough or sore throat",
            "Stomach upset",
            "Fatigue",
            "Minor injury",
        ],
        label_visibility="collapsed"
    )

    st.markdown("<div class='section-title'>Chronic Conditions</div>", unsafe_allow_html=True)
    chronic = st.multiselect(
        "Chronic conditions (optional)",
        ["Diabetes", "Heart disease", "Asthma", "Hypertension", "Cancer", "Pregnancy"],
        label_visibility="collapsed"
    )

with right:
    st.markdown("<div class='section-title'>⚠️ Safety Disclaimer</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='muted'>This assistant provides general information and triage guidance only. It does not diagnose, treat, or replace a licensed medical professional.</div>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<div class='muted'><strong>If you think you have a medical emergency, call your local emergency number immediately.</strong></div>",
        unsafe_allow_html=True
    )

risk = "low"
if any(
    item in symptoms
    for item in [
        "Severe chest pain",
        "Trouble breathing",
        "Fainting or loss of consciousness",
        "Severe bleeding",
        "Sudden weakness or numbness on one side",
        "Confusion or disorientation",
    ]
):
    risk = "high"
elif any(
    item in symptoms
    for item in [
        "High fever (over 103 F / 39.4 C)",
        "Persistent vomiting",
        "Severe headache with stiff neck",
        "Moderate pain",
    ]
) or (age_group == "65+" and len(symptoms) > 0):
    risk = "medium"

st.markdown("<br><br>", unsafe_allow_html=True)

result_col1, result_col2 = st.columns([1.2, 1.5], gap="large")

with result_col1:
    st.markdown("<div class='result-title'>Triage Result</div>", unsafe_allow_html=True)
    
    if action_emergency:
        st.markdown("<div class='result-badge result-badge-red'>🚨 Emergency</div>", unsafe_allow_html=True)
        st.markdown("<div class='result-text'><strong>Seek emergency care immediately.</strong></div>", unsafe_allow_html=True)
    elif action_self:
        st.markdown("<div class='result-badge result-badge-green'>✓ Self-Care</div>", unsafe_allow_html=True)
        st.markdown("<div class='result-text'>Monitor your symptoms and use self-care measures at home.</div>", unsafe_allow_html=True)
    elif risk == "high":
        st.markdown("<div class='result-badge result-badge-red'>🚨 Emergency</div>", unsafe_allow_html=True)
        st.markdown("<div class='result-text'><strong>Seek emergency care immediately.</strong></div>", unsafe_allow_html=True)
    elif risk == "medium":
        st.markdown("<div class='result-badge result-badge-yellow'>⚠ Urgent</div>", unsafe_allow_html=True)
        st.markdown("<div class='result-text'>Contact a healthcare professional or urgent care soon.</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='result-badge result-badge-green'>✓ Self-Care</div>", unsafe_allow_html=True)
        st.markdown("<div class='result-text'>Monitor your symptoms and use self-care measures at home.</div>", unsafe_allow_html=True)

with result_col2:
    st.markdown("<div class='result-title'>Next Steps</div>", unsafe_allow_html=True)
    
    if action_emergency:
        st.markdown("<ul class='result-steps'><li>Call local emergency services immediately.</li><li>Do not drive yourself if symptoms are severe.</li><li>Keep a list of medications and conditions ready.</li></ul>", unsafe_allow_html=True)
    elif action_self:
        st.markdown("<ul class='result-steps'><li>Rest and hydrate.</li><li>Use over-the-counter remedies as appropriate.</li><li>Reassess if symptoms persist beyond a few days.</li></ul>", unsafe_allow_html=True)
    elif risk == "high":
        st.markdown("<ul class='result-steps'><li>Call local emergency services immediately.</li><li>Do not drive yourself if symptoms are severe.</li><li>Keep a list of medications and conditions ready.</li></ul>", unsafe_allow_html=True)
    elif risk == "medium":
        st.markdown("<ul class='result-steps'><li>Schedule a same-day or next-day medical visit.</li><li>If symptoms worsen, seek urgent care.</li><li>Stay hydrated and monitor temperature.</li></ul>", unsafe_allow_html=True)
    else:
        st.markdown("<ul class='result-steps'><li>Rest and hydrate.</li><li>Use over-the-counter remedies as appropriate.</li><li>Reassess if symptoms persist beyond a few days.</li></ul>", unsafe_allow_html=True)
    
    if chronic:
        st.markdown("<hr style='margin: 20px 0; border: 1px solid #475569;'>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-text'><strong>Chronic conditions noted:</strong> {', '.join(chronic)}</div>", unsafe_allow_html=True)
        st.markdown("<div class='result-text'>Consider contacting your clinician if symptoms change or persist.</div>", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["📊 Health Signals", "💪 Wellness", "🛡️ Prevention", "🚨 When to Get Help"])

with tab1:
    st.markdown("<div class='signal-panel'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Health Signal Snapshot</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='muted'>Track wearable-style signals to get a readiness score and micro-coaching. "
        "This is not a medical device.</div>",
        unsafe_allow_html=True
    )

    st.markdown("<div class='signal-kicker'>Signal Inputs</div>", unsafe_allow_html=True)
    signal_cols = st.columns(2, gap="large")
    with signal_cols[0]:
        st.subheader("Recovery")
        sleep_hours = st.slider("Sleep (hours)", 0.0, 12.0, 7.0, 0.5, format="%.1f")
        st.caption(f"Current: {sleep_hours:.1f} h")
        hydration = st.slider("Hydration (glasses)", 0, 12, 6, 1)
        st.caption(f"Current: {hydration} glasses")
        resting_hr = st.slider("Resting heart rate (bpm)", 40, 120, 70, 1)
        st.caption(f"Current: {resting_hr} bpm")

    with signal_cols[1]:
        st.subheader("Daily Load")
        steps = st.slider("Steps (today)", 0, 20000, 6000, 500, format="%d")
        st.caption(f"Current: {steps} steps")
        activity_minutes = st.slider("Active minutes", 0, 180, 30, 5, format="%d")
        st.caption(f"Current: {activity_minutes} minutes")
        stress = st.slider("Stress level (1-10)", 1, 10, 4, 1, format="%d")
        st.caption(f"Current: {stress}/10")

    score = 100
    if sleep_hours < 7:
        score -= int((7 - sleep_hours) * 7)
    elif sleep_hours > 9:
        score -= int((sleep_hours - 9) * 2)

    if steps < 6000:
        score -= int(((6000 - steps) / 6000) * 15)
    elif steps > 12000:
        score += 5

    if resting_hr > 80:
        score -= int((resting_hr - 80) * 0.8)
    elif resting_hr < 50:
        score -= int((50 - resting_hr) * 1)

    if stress > 3:
        score -= int((stress - 3) * 4)

    if hydration < 6:
        score -= int((6 - hydration) * 3)

    if activity_minutes < 20:
        score -= 6
    elif activity_minutes > 90:
        score += 4

    score = max(0, min(100, score))

    if score >= 75:
        readiness_label = "High readiness"
    elif score >= 55:
        readiness_label = "Moderate readiness"
    else:
        readiness_label = "Low readiness"

    st.markdown("<div class='signal-kicker'>Snapshot Highlights</div>", unsafe_allow_html=True)
    highlight_cols = st.columns(4)
    highlight_cols[0].metric("Sleep", f"{sleep_hours}h")
    highlight_cols[1].metric("Steps", f"{steps}")
    highlight_cols[2].metric("Resting HR", f"{resting_hr} bpm")
    highlight_cols[3].metric("Stress", f"{stress}/10")

    st.markdown("<div class='section-title'>Readiness Score</div>", unsafe_allow_html=True)
    st.progress(score)
    st.metric("Score", f"{score}/100", readiness_label)

    current_snapshot = build_readiness_snapshot(
        score,
        readiness_label,
        sleep_hours,
        steps,
        hydration,
        resting_hr,
        stress,
        activity_minutes,
    )

    st.download_button(
        "⬇️ Export readiness snapshot (CSV)",
        data=snapshot_to_csv(current_snapshot),
        file_name=f"health_snapshot_{datetime.utcnow().strftime('%Y%m%d_%H%M')}.csv",
        mime="text/csv",
    )

    st.markdown("---")

    store = load_signals_store()
    baseline = store.get("baseline")

    st.markdown("<div class='section-title'>Baseline Comparison</div>", unsafe_allow_html=True)
    baseline_cols = st.columns([1, 1])
    with baseline_cols[0]:
        if st.button("💾 Save my baseline", type="primary"):
            store["baseline"] = current_snapshot
            store["history"].insert(0, current_snapshot)
            save_signals_store(store)
            baseline = current_snapshot
            st.success("Baseline saved.")
    with baseline_cols[1]:
        if baseline and st.button("🧹 Clear baseline", type="secondary"):
            store["baseline"] = None
            save_signals_store(store)
            baseline = None
            st.success("Baseline cleared.")

    if baseline:
        st.caption(f"Baseline set on {baseline.get('created_at', '')}")

        def delta_value(value, base_value):
            try:
                return value - base_value
            except Exception:
                return 0

        metric_cols_1 = st.columns(3)
        metric_cols_1[0].metric(
            "Score",
            f"{score}/100",
            f"{delta_value(score, baseline.get('score', 0)):+}"
        )
        metric_cols_1[1].metric(
            "Sleep (hrs)",
            f"{sleep_hours}",
            f"{delta_value(sleep_hours, baseline.get('sleep_hours', 0)):+.1f}"
        )
        metric_cols_1[2].metric(
            "Steps",
            f"{steps}",
            f"{delta_value(steps, baseline.get('steps', 0)):+.0f}"
        )

        metric_cols_2 = st.columns(3)
        metric_cols_2[0].metric(
            "Resting HR",
            f"{resting_hr} bpm",
            f"{delta_value(resting_hr, baseline.get('resting_hr', 0)):+.0f}"
        )
        metric_cols_2[1].metric(
            "Stress",
            f"{stress}/10",
            f"{delta_value(stress, baseline.get('stress', 0)):+.0f}"
        )
        metric_cols_2[2].metric(
            "Hydration",
            f"{hydration}",
            f"{delta_value(hydration, baseline.get('hydration', 0)):+.0f}"
        )

        metric_cols_3 = st.columns(2)
        metric_cols_3[0].metric(
            "Active Minutes",
            f"{activity_minutes}",
            f"{delta_value(activity_minutes, baseline.get('activity_minutes', 0)):+.0f}"
        )
        metric_cols_3[1].metric(
            "Readiness",
            readiness_label,
        )
    else:
        st.caption("Save a baseline to compare today against your starting point.")

    st.markdown("<div class='section-title'>Trend History</div>", unsafe_allow_html=True)
    history_cols = st.columns([1, 1, 1])
    with history_cols[0]:
        if st.button("📌 Log today", type="primary"):
            history = store.get("history", [])
            history.insert(0, current_snapshot)
            store["history"] = history[:90]
            save_signals_store(store)
            st.success("Today's snapshot logged.")
    with history_cols[1]:
        if store.get("history") and st.button("🗑 Clear history", type="secondary"):
            store["history"] = []
            save_signals_store(store)
            st.success("History cleared.")

    history = store.get("history", [])
    if history:
        recent = history[:7]
        avg_score = sum(item.get("score", 0) for item in recent) / len(recent)
        avg_sleep = sum(item.get("sleep_hours", 0) for item in recent) / len(recent)
        avg_stress = sum(item.get("stress", 0) for item in recent) / len(recent)

        st.markdown("**Last 7 Days Average**")
        avg_cols = st.columns(3)
        avg_cols[0].metric("Score", f"{avg_score:.0f}/100")
        avg_cols[1].metric("Sleep", f"{avg_sleep:.1f}h")
        avg_cols[2].metric("Stress", f"{avg_stress:.1f}/10")

        ordered_history = list(reversed(history))
        multi_data = []
        for idx, entry in enumerate(ordered_history, start=1):
            multi_data.append({"day": idx, "metric": "Score", "value": entry.get("score", 0)})
            multi_data.append({"day": idx, "metric": "Sleep", "value": entry.get("sleep_hours", 0)})
            multi_data.append({"day": idx, "metric": "Stress", "value": entry.get("stress", 0)})

        st.markdown("**Multi-Metric Trend**")
        st.caption("Legend note: Score is 0-100, Sleep is hours, Stress is 1-10. Lines share one axis, so compare direction not magnitude.")
        st.markdown("<div class='signal-card'>", unsafe_allow_html=True)
        st.vega_lite_chart(
            {
                "data": {"values": multi_data},
                "layer": [
                    {
                        "mark": {"type": "line", "point": True},
                        "encoding": {
                            "x": {"field": "day", "type": "quantitative", "title": "Day", "axis": {"tickCount": 7}},
                            "y": {"field": "value", "type": "quantitative", "title": "Value", "axis": {"tickCount": 6}},
                            "color": {"field": "metric", "type": "nominal"},
                        },
                    },
                    {
                        "mark": {"type": "text", "dy": -10, "fontSize": 11, "color": "#0f172a"},
                        "encoding": {
                            "x": {"field": "day", "type": "quantitative"},
                            "y": {"field": "value", "type": "quantitative"},
                            "text": {"field": "value", "type": "quantitative", "format": ".1f"},
                            "color": {"field": "metric", "type": "nominal"},
                        },
                    },
                ],
                "config": {
                    "background": "#ffffff",
                    "axis": {
                        "gridColor": "#94a3b8",
                        "gridOpacity": 0.6,
                        "domainColor": "#64748b",
                        "labelColor": "#0f172a",
                        "labelFontSize": 12,
                        "titleColor": "#0f172a",
                        "titleFontSize": 12,
                    },
                    "legend": {"labelColor": "#0f172a", "titleColor": "#0f172a"},
                },
            },
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

        metric_options = {
            "Readiness Score": "score",
            "Sleep Hours": "sleep_hours",
            "Steps": "steps",
            "Resting HR": "resting_hr",
            "Stress": "stress",
            "Hydration": "hydration",
            "Active Minutes": "activity_minutes",
        }
        selected_metric = st.selectbox("Metric to chart", list(metric_options.keys()))
        metric_key = metric_options[selected_metric]
        values = [entry.get(metric_key, 0) for entry in ordered_history]
        metric_data = [{"day": idx + 1, "value": value} for idx, value in enumerate(values)]
        st.markdown("<div class='signal-card'>", unsafe_allow_html=True)
        st.vega_lite_chart(
            {
                "data": {"values": metric_data},
                "layer": [
                    {
                        "mark": {"type": "line", "point": True},
                        "encoding": {
                            "x": {"field": "day", "type": "quantitative", "title": "Day", "axis": {"tickCount": 7}},
                            "y": {"field": "value", "type": "quantitative", "title": selected_metric, "axis": {"tickCount": 6}},
                        },
                    },
                    {
                        "mark": {"type": "text", "dy": -10, "fontSize": 11, "color": "#0f172a"},
                        "encoding": {
                            "x": {"field": "day", "type": "quantitative"},
                            "y": {"field": "value", "type": "quantitative"},
                            "text": {"field": "value", "type": "quantitative", "format": ".1f"},
                        },
                    },
                ],
                "config": {
                    "background": "#ffffff",
                    "axis": {
                        "gridColor": "#94a3b8",
                        "gridOpacity": 0.6,
                        "domainColor": "#64748b",
                        "labelColor": "#0f172a",
                        "labelFontSize": 12,
                        "titleColor": "#0f172a",
                        "titleFontSize": 12,
                    },
                },
            },
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)
        st.caption("Latest logs (newest first)")
        for entry in history[:5]:
            st.markdown(
                f"- {entry.get('created_at', '')} • Score {entry.get('score', 0)}/100 • "
                f"Sleep {entry.get('sleep_hours', 0)}h • Steps {entry.get('steps', 0)}"
            )
    else:
        st.caption("Log today to start your trend history.")

    tips = []
    if sleep_hours < 7:
        tips.append("Prioritize a consistent bedtime and aim for 7-9 hours.")
    if hydration < 6:
        tips.append("Add water breaks every 2-3 hours.")
    if steps < 6000:
        tips.append("Take a 10-15 minute walk after meals.")
    if stress > 6:
        tips.append("Try a 3-minute breathing reset or short stretch.")
    if resting_hr > 80:
        tips.append("Keep activity light today and monitor how you feel.")
    if activity_minutes < 20:
        tips.append("Add a short mobility or light cardio session.")

    if tips:
        st.markdown("**Micro-Coaching Tips**")
        st.markdown("\n".join([f"- {tip}" for tip in tips]))
    else:
        st.markdown("**Micro-Coaching Tips**")
        st.markdown("- Keep your current rhythm and recover well.")
    st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("<div class='section-title'>Daily Wellness Basics</div>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size: 17px; color: #e2e8f0; line-height: 1.9;'>"
        "<p><strong>Sleep:</strong> 7-9 hours per night for optimal recovery.</p>"
        "<p><strong>Exercise:</strong> Aim for 150 minutes of moderate activity weekly.</p>"
        "<p><strong>Nutrition:</strong> Eat balanced meals with vegetables, protein, and whole grains.</p>"
        "<p><strong>Hydration:</strong> Stay hydrated throughout the day.</p>"
        "</div>",
        unsafe_allow_html=True
    )

with tab3:
    st.markdown("<div class='section-title'>Prevention Checklist</div>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size: 17px; color: #e2e8f0; line-height: 1.9;'>"
        "<p><strong>Hygiene:</strong> Wash hands regularly with soap and water.</p>"
        "<p><strong>Vaccinations:</strong> Keep your immunizations up to date.</p>"
        "<p><strong>Lifestyle:</strong> Avoid smoking and limit alcohol consumption.</p>"
        "<p><strong>Health:</strong> Maintain a healthy weight through diet and exercise.</p>"
        "</div>",
        unsafe_allow_html=True
    )

with tab4:
    st.markdown("<div class='section-title'>When to Seek Medical Help</div>", unsafe_allow_html=True)
    st.markdown(
        "<div style='font-size: 17px; color: #e2e8f0; line-height: 1.9;'>"
        "<p><strong>Worsening symptoms:</strong> Symptoms suddenly get worse or don't improve.</p>"
        "<p><strong>Severe dehydration:</strong> You cannot keep fluids down.</p>"
        "<p><strong>Persistent fever:</strong> High fever lasts more than 48 hours.</p>"
        "<p><strong>Unusual symptoms:</strong> New or unexpected symptoms appear.</p>"
        "</div>",
        unsafe_allow_html=True
    )

