import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import sys
sys.path.append('..')

st.set_page_config(page_title="Gen-E | Library", page_icon="📚", layout="wide")

# Custom CSS for modern Library page
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }
    
    /* Header styling */
    .buddy-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #a855f7 100%);
        padding: 60px 50px;
        border-radius: 32px;
        text-align: center;
        margin: 20px auto;
        max-width: 95%;
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.4), 0 0 80px rgba(168, 85, 247, 0.2);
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
        font-size: 3.5em;
        font-weight: 800;
        margin: 0;
        text-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        letter-spacing: 1px;
        transition: transform 0.3s ease;
    }
    
    .buddy-header p {
        color: #f3e8ff;
        font-size: 1.3em;
        margin: 16px 0 0 0;
        font-weight: 500;
        letter-spacing: 0.5px;
    }

    .buddy-header .sub-text {
        color: #e9d5ff;
        font-size: 1em;
        margin: 12px 0 0 0;
        font-weight: 400;
    }

    .feature-badge {
        display: inline-block;
        background: rgba(200, 150, 255, 0.25);
        color: #f3e8ff;
        padding: 10px 20px;
        border-radius: 24px;
        font-size: 0.95em;
        font-weight: 600;
        margin: 12px 8px 0 8px;
        border: 1.5px solid rgba(200, 150, 255, 0.4);
        backdrop-filter: blur(5px);
        transition: all 0.3s ease;
    }

    .feature-badge:hover {
        background: rgba(200, 150, 255, 0.4);
        border-color: rgba(200, 150, 255, 0.6);
        transform: translateY(-2px);
    }
    
    /* Section titles */
    .section-title {
        font-size: 24px;
        font-weight: 700;
        margin: 24px 0 12px 0;
        color: #f1f5f9;
    }

    .muted {
        color: #cbd5e1;
        font-size: 16px;
        margin-bottom: 16px;
        line-height: 1.7;
    }
    
    /* Info box */
    .info-box {
        background: linear-gradient(145deg, #1e293b, #334155);
        border: 1px solid #475569;
        border-left: 4px solid #667eea;
        border-radius: 12px;
        padding: 20px;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    
    .info-box-text {
        color: #e2e8f0;
        font-size: 15px;
        line-height: 1.7;
        margin: 0;
    }
    
    /* Selected area badge */
    .selected-badge {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 20px;
        border-radius: 10px;
        text-align: center;
        font-weight: 600;
        font-size: 14px;
        margin: 8px 0;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    
    /* Resource cards */
    .resource-card {
        background: linear-gradient(145deg, #1e293b, #334155);
        color: white;
        padding: 24px;
        border-radius: 12px;
        margin: 12px 0;
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.25);
        border: 1px solid #475569;
        transition: all 0.3s ease;
    }
    
    .resource-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 24px rgba(102, 126, 234, 0.35);
    }
    
    .resource-card h3 {
        margin-top: 0;
        color: #f8fafc;
        font-size: 20px;
    }
    
    .resource-card p {
        color: #cbd5e1;
        margin: 0;
        line-height: 1.6;
    }

    /* Planner card */
    .planner-card {
        background: linear-gradient(145deg, #111827, #1f2937);
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 20px;
        margin: 16px 0 24px 0;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.35);
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 28px;
        font-weight: 600;
        font-size: 15px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5);
    }
    
    /* Multiselect styling */
    [data-baseweb="select"] {
        background: #1e293b !important;
        border: 1px solid #475569 !important;
        border-radius: 10px !important;
    }
    
    [data-baseweb="select"] > div {
        background: #1e293b !important;
        color: #f1f5f9 !important;
    }
    
    /* Text colors */
    .stMarkdown p, .stMarkdown li {
        line-height: 1.8;
        color: #e2e8f0;
        font-size: 15px;
    }
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
        color: #f1f5f9;
        font-weight: 700;
    }
    
    /* Column styling */
    [data-testid="column"] {
        background: transparent !important;
        border: none !important;
    }
    
    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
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
    </style>
""", unsafe_allow_html=True)

areas_of_interest = [
    "Artificial Intelligence (AI)",
    "Machine Learning (ML)",
    "Deep Learning",
    "Natural Language Processing (NLP)",
    "Computer Vision",
    "Data Science",
    "Web Development",
    "Mobile App Development",
    "Software Engineering",
    "Cloud Computing",
    "Cybersecurity",
    "Blockchain",
    "Internet of Things (IoT)",
    "Augmented Reality (AR)",
    "Virtual Reality (VR)",
    "Game Development",
    "UI/UX Design",
    "Data Analytics",
    "Robotics",
    "Biotechnology",
    "Space Exploration",
    "Renewable Energy",
    "Sports",
    "Music",
    "Art and Design",
    "Finance and Economics",
    "Healthcare",
    "Education",
    "Environmental Science",
    "Philosophy",
    "History",
    "Travel",
    "Cuisine",
    "Fitness and Wellness",
    "Photography",
    "Film and Cinema",
    "Literature",
    "Philanthropy",
    "Social Impact",
    "Fashion",
    "Gaming",
    "Astrophysics",
    "Psychology",
    "Political Science",
    "Languages and Linguistics",
    "Mathematics",
    "Physics",
    "Chemistry",
    "Biology",
    "Geology",
    "Astronomy",
    "Medicine",
    "Automotive Technology",
    "Electrical Engineering",
    "Civil Engineering",
    "Mechanical Engineering",
    "Aerospace Engineering",
    "Telecommunications",
    "Cryptocurrencies",
    "Digital Marketing",
    "E-commerce",
    "Human-Computer Interaction",
    "Ethical Hacking",
    "Quantum Computing"
]

# Load environment variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-2.5-flash')

# Page Header
st.markdown("""
<div class="buddy-header">
    <h1>📚 Library</h1>
    <p>Knowledge & Resources Hub</p>
    <div class="sub-text">Discover curated content in your areas of interest</div>
    <div>
        <span class="feature-badge">Expert Resources</span>
        <span class="feature-badge">Learning Paths</span>
        <span class="feature-badge">Community Insights</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Main Content
st.markdown("<div class='section-title'>🎯 Select Your Areas of Interest</div>", unsafe_allow_html=True)
st.markdown("<div class='muted'>Choose one or more topics to discover relevant resources, blogs, hackathons, and conferences.</div>", unsafe_allow_html=True)

st.markdown("""
<div class="info-box">
    <p class="info-box-text">💡 You can select multiple areas to get diverse resources</p>
</div>
""", unsafe_allow_html=True)

# Interest Selection
st.markdown("<div class='section-title'>📌 Available Topics</div>", unsafe_allow_html=True)

area_of_interest = st.multiselect(
    "Select topics (you can search to filter):",
    areas_of_interest,
    max_selections=10,
    help="Select up to 10 areas of interest"
)

# Selected areas display
if area_of_interest:
    st.markdown("<div class='section-title'>✅ Selected Areas</div>", unsafe_allow_html=True)
    
    # Display in grid
    num_cols = min(len(area_of_interest), 4)
    selected_cols = st.columns(num_cols)
    for idx, area in enumerate(area_of_interest):
        with selected_cols[idx % num_cols]:
            st.markdown(f"""
            <div class="selected-badge">
                {area}
            </div>
            """, unsafe_allow_html=True)

st.divider()

# Submit and Get Recommendations
st.markdown("<div class='section-title'>📊 Get Recommendations</div>", unsafe_allow_html=True)
st.markdown("<div class='muted'>Click the button to discover relevant resources for your selected areas</div>", unsafe_allow_html=True)

submit_button = st.button('🚀 Get Resources', use_container_width=False, type="primary")

# Display Results
if submit_button:
    if area_of_interest:
        prompt = f"""
        Based on user area of interest, fetch the most related recent blogs, hackathons, conferences, 
        and updates and YouTube videos and news in these areas. 
        
        Provide links along with a brief description for each recommendation.
        
        Format the response with clear sections:
        - Latest Blogs
        - Upcoming Hackathons
        - Conferences & Events
        - YouTube Resources
        - News & Updates
        
        MY AREAS OF INTEREST ARE:
        {chr(10).join([f"• {area}" for area in area_of_interest])}
        """
        
        with st.spinner('🔍 Searching for resources...'):
            try:
                response = model.generate_content(prompt)
                
                st.markdown("<div class='section-title'>📚 Recommended Resources</div>", unsafe_allow_html=True)
                st.markdown(response.text)
                
                # Add download option
                st.divider()
                st.markdown("<div class='section-title'>📥 Export Resources</div>", unsafe_allow_html=True)
                resources_text = response.text
                st.download_button(
                    label="📥 Download as Text File",
                    data=resources_text,
                    file_name="gen_e_resources.txt",
                    mime="text/plain"
                )
                
            except Exception as e:
                st.error(f"❌ Unable to fetch resources: {str(e)}")
                st.info("Please check your API key and try again.")
    else:
        st.warning("⚠️ Please select at least one area of interest")

st.divider()

# Skill Sprint Planner Section
st.markdown("<div class='section-title'>🧭 Skill Sprint Planner</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='muted'>Create a short learning sprint tailored to your goal and available time.</div>",
    unsafe_allow_html=True
)

with st.expander("Open Skill Sprint Planner", expanded=False):
    st.markdown("<div class='planner-card'>", unsafe_allow_html=True)
    goal = st.text_input("Your learning goal", placeholder="e.g., Build a small NLP chatbot")
    timeframe = st.selectbox("Timeframe", ["1 week", "2 weeks", "1 month", "2 months"], index=1)
    experience = st.selectbox("Your experience level", ["Beginner", "Intermediate", "Advanced"], index=0)
    plan_button = st.button("✨ Generate Sprint Plan", use_container_width=False)
    st.markdown("</div>", unsafe_allow_html=True)

if plan_button:
    if goal.strip():
        planner_prompt = (
            "Create a concise learning sprint plan with 5-7 bullet steps. "
            f"Goal: {goal}. Timeframe: {timeframe}. Level: {experience}. "
            "Include suggested resources types and a measurable outcome."
        )
        if api_key:
            with st.spinner("🧠 Building your sprint plan..."):
                try:
                    plan_response = model.generate_content(planner_prompt)
                    st.markdown("<div class='section-title'>✅ Your Sprint Plan</div>", unsafe_allow_html=True)
                    st.markdown(plan_response.text)
                except Exception as e:
                    st.error(f"❌ Unable to generate plan: {str(e)}")
                    st.info("Please check your API key and try again.")
        else:
            st.markdown("<div class='section-title'>✅ Your Sprint Plan</div>", unsafe_allow_html=True)
            st.markdown(
                "- Define a clear mini-project that matches your goal.\n"
                "- Break it into 5-7 small tasks and map them to your timeframe.\n"
                "- Use 1 tutorial + 1 reference resource per task.\n"
                "- Build and test incrementally each day.\n"
                "- Wrap up with a short demo or write-up."
            )
    else:
        st.warning("⚠️ Please enter a learning goal to generate a plan.")
