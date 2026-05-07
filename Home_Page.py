import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

st.set_page_config(page_title="Gen-E", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

# Custom CSS for modern and interactive UI
st.markdown("""
    <style>
    /* General styling */
    :root {
        --primary-color: #667eea;
        --secondary-color: #764ba2;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --light-bg: #f3f4f6;
        --card-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Main header with gradient */
    .main-header {
        text-align: center;
        padding: 60px 30px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #a855f7 100%);
        border-radius: 20px;
        color: white;
        margin-bottom: 40px;
        box-shadow: 0 12px 40px rgba(102, 126, 234, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2);
        animation: slideInDown 0.8s ease-out;
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 1px, transparent 1px);
        background-size: 50px 50px;
        animation: drift 20s linear infinite;
        pointer-events: none;
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 4rem;
        font-weight: 800;
        letter-spacing: 3px;
        text-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        position: relative;
        z-index: 1;
    }
    
    .main-header p {
        margin: 12px 0;
        opacity: 0.98;
        font-weight: 500;
        font-size: 1.1rem;
        position: relative;
        z-index: 1;
    }
    
    .main-header:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.5), 0 0 40px rgba(164, 85, 247, 0.3);
    }
    
    .main-header:hover h1 {
        text-shadow: 0 6px 20px rgba(0, 0, 0, 0.3), 0 0 20px rgba(255, 255, 255, 0.2);
    }
    
    @keyframes slideInDown {
        from {
            opacity: 0;
            transform: translateY(-40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes drift {
        0% { transform: translate(0, 0); }
        50% { transform: translate(25px, 25px); }
        100% { transform: translate(0, 0); }
    }
    
    /* Feature boxes */
    .feature-box {
        background-color: white;
        padding: 25px;
        border-radius: 12px;
        margin: 15px 0;
        border-left: 5px solid #667eea;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    }
    
    .feature-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.25);
        border-left-color: #764ba2;
    }
    
    .feature-title {
        font-size: 22px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .feature-box p {
        color: #6b7280;
        line-height: 1.6;
        margin: 0;
        font-size: 15px;
    }
    
    /* Quick start section */
    .quick-start-item {
        background: linear-gradient(135deg, #f3f4f6 0%, #ffffff 100%);
        padding: 20px;
        border-radius: 10px;
        margin: 12px 0;
        border-left: 4px solid #667eea;
    }
    
    .quick-start-item h3 {
        margin: 0 0 10px 0;
        color: #667eea;
        font-size: 18px;
    }
    
    .quick-start-item ul {
        margin: 8px 0;
        padding-left: 20px;
    }
    
    .quick-start-item li {
        color: #6b7280;
        margin: 6px 0;
        line-height: 1.6;
    }
    
    /* Stats section */
    .stat-box {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        border-radius: 10px;
        border: 2px solid #667eea30;
    }
    
    .stat-number {
        font-size: 32px;
        font-weight: 800;
        color: #667eea;
        margin: 0;
    }
    
    .stat-label {
        color: #6b7280;
        font-size: 14px;
        margin: 8px 0 0 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 30px 20px;
        background: linear-gradient(135deg, #f9fafb 0%, #ffffff 100%);
        border-top: 1px solid #e5e7eb;
        border-radius: 10px;
        margin-top: 40px;
    }
    
    .footer p {
        margin: 5px 0;
        color: #6b7280;
    }
    
    .footer-title {
        color: #667eea;
        font-weight: 700;
        font-size: 18px;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Dark theme feature cards - Healthcare themed */
    .dark-feature-card {
        background: linear-gradient(145deg, #0b3b3a 0%, #0f766e 55%, #16a34a 100%);
        padding: 36px;
        border-radius: 16px;
        margin: 16px 0;
        border: 1px solid #0f766e;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        box-shadow: 0 12px 28px rgba(6, 95, 70, 0.35), 0 0 0 0 rgba(16, 185, 129, 0);
        position: relative;
        overflow: hidden;
        height: 400px;
        min-height: 400px;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
    }
    
    .dark-feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0) 100%);
        opacity: 0;
        transition: opacity 0.4s ease;
        pointer-events: none;
    }
    
    .dark-feature-card:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 40px rgba(16, 185, 129, 0.4), 0 0 30px rgba(16, 185, 129, 0.15);
        border-color: #5eead4;
    }
    
    .dark-feature-card:hover::before {
        opacity: 1;
    }
    
    .dark-feature-icon {
        width: 60px;
        height: 60px;
        border-radius: 12px;
        border: 2px solid #5eead4;
        color: #ecfeff;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
        margin-bottom: 16px;
        background: linear-gradient(135deg, rgba(15, 118, 110, 0.5), rgba(5, 150, 105, 0.3));
        transition: all 0.4s ease;
        box-shadow: 0 4px 15px rgba(94, 234, 212, 0.2);
    }
    
    .dark-feature-card:hover .dark-feature-icon {
        border-color: #ecfeff;
        box-shadow: 0 8px 25px rgba(94, 234, 212, 0.4);
        transform: rotate(5deg) scale(1.1);
    }
    
    .dark-feature-title {
        font-size: 28px;
        font-weight: 800;
        color: #ecfeff;
        margin-bottom: 16px;
        letter-spacing: 0.5px;
        min-height: 70px;
        display: flex;
        align-items: center;
    }
    
    .dark-feature-description {
        color: #dcfce7;
        line-height: 1.7;
        font-size: 16px;
        margin: 0;
        font-weight: 500;
        flex-grow: 1;
    }

    /* AI Insight Summary */
    .insight-card {
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.9), rgba(30, 41, 59, 0.95));
        border: 1px solid rgba(99, 102, 241, 0.35);
        border-radius: 18px;
        padding: 28px;
        margin: 0 0 24px 0;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.35);
    }

    .insight-title {
        font-size: 22px;
        font-weight: 800;
        color: #e2e8f0;
        margin-bottom: 12px;
        letter-spacing: 0.4px;
    }

    .insight-subtitle {
        color: #cbd5f5;
        margin-bottom: 16px;
        font-size: 15px;
    }

    .insight-list li {
        color: #e2e8f0;
        line-height: 1.8;
        margin: 8px 0;
        font-size: 15px;
    }
    
    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# Main Header
st.markdown("""
<div class="main-header">
    <h1>💫 Gen-E</h1>
    <p>Your Intelligent AI Assistant Platform</p>
    <p style="font-size: 16px; margin-top: 14px; opacity: 0.92;">Powered by Google Generative AI • Multi-Purpose Intelligence</p>
</div>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner=False, ttl=3600)
def get_insight_points():
    fallback = [
        "Explore each assistant to find the right tool for the job.",
        "Start with Docx AI for fast document summaries and Q&A.",
        "Use Healthcare Assistant for safe, non-diagnostic guidance.",
    ]

    if not api_key:
        return fallback

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = (
            "Create 3 short bullet insights for the Gen-E home page. "
            "Each bullet should be concise and helpful. No markdown, no numbering."
        )
        response = model.generate_content(prompt)
        lines = [line.strip("- ") for line in response.text.split("\n") if line.strip()]
        return lines[:3] if lines else fallback
    except Exception:
        return fallback


insight_points = get_insight_points()
st.markdown("""
<div class="insight-card">
    <div class="insight-title">✨ AI Insight Summary</div>
    <div class="insight-subtitle">Personalized highlights to guide your next step.</div>
    <ul class="insight-list">
        {items}
    </ul>
</div>
""".format(items="".join([f"<li>{point}</li>" for point in insight_points])), unsafe_allow_html=True)

# Welcome Section
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🌟 Welcome to Gen-E!")
    st.markdown("""
    Gen-E is an **advanced AI-powered platform** that brings multiple intelligent features 
    right to your fingertips. Whether you need a **conversational AI buddy**, **document analysis**, 
    **health triage**, or **knowledge discovery**, we've got you covered with powerful AI capabilities!
    """)

with col2:
    st.info("💡 **Pro Tip:** Explore all features using the sidebar navigation!")

# Features Section with Dark Theme
st.markdown("---")
st.markdown("### ✨ Key Features & Capabilities")

feat_col1, feat_col2, feat_col3 = st.columns(3, gap="large")

with feat_col1:
    st.markdown("""
    <div class="dark-feature-card">
        <div class="dark-feature-icon">💬</div>
        <div class="dark-feature-title">My Buddy</div>
        <p class="dark-feature-description">Have intelligent conversations with your AI assistant. Get answers, ideas, and assistance with image analysis and multi-language support.</p>
    </div>
    """, unsafe_allow_html=True)

with feat_col2:
    st.markdown("""
    <div class="dark-feature-card">
        <div class="dark-feature-icon">📄</div>
        <div class="dark-feature-title">Docx AI</div>
        <p class="dark-feature-description">Upload and analyze PDF documents. Get AI-powered insights, summaries, and answers from your files with context-aware responses.</p>
    </div>
    """, unsafe_allow_html=True)

with feat_col3:
    st.markdown("""
    <div class="dark-feature-card">
        <div class="dark-feature-icon">🏥</div>
        <div class="dark-feature-title">Healthcare Assistant</div>
        <p class="dark-feature-description">Get AI-guided health triage, symptom checking with risk assessment, and wellness recommendations. Not a substitute for professional medical advice.</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <p class="footer-title">✨ Gen-E © 2024</p>
    <p>Empowering you with advanced intelligent AI tools</p>
    <p style="font-size: 13px; margin-top: 15px; color: #9ca3af;">Made with 💜 for better productivity and intelligence</p>
</div>
""", unsafe_allow_html=True)