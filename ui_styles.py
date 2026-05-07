# Universal UI Styles for Gen-E Project
import streamlit as st

def apply_global_styles():
    """Apply consistent styling across all pages"""
    st.markdown("""
        <style>
        /* Root color variables */
        :root {
            --primary-color: #667eea;
            --secondary-color: #764ba2;
            --success-color: #10b981;
            --warning-color: #f59e0b;
            --danger-color: #ef4444;
            --light-bg: #f3f4f6;
            --card-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        /* Main container styling */
        .main {
            background-color: #f9fafb;
        }
        
        /* Page headers */
        .page-header {
            padding: 30px 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
            margin-bottom: 25px;
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
        }
        
        .page-header h1 {
            margin: 0;
            font-size: 2.5rem;
            font-weight: 800;
        }
        
        .page-header p {
            margin: 8px 0 0 0;
            opacity: 0.95;
        }
        
        /* Input boxes */
        .input-section {
            background: white;
            padding: 20px;
            border-radius: 10px;
            margin: 15px 0;
            border: 1px solid #e5e7eb;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }
        
        .input-section-title {
            color: #667eea;
            font-weight: 700;
            margin-bottom: 15px;
            font-size: 16px;
        }
        
        /* Card styling */
        .card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #e5e7eb;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
            margin: 10px 0;
            transition: all 0.3s ease;
        }
        
        .card:hover {
            box-shadow: 0 8px 16px rgba(102, 126, 234, 0.15);
            transform: translateY(-2px);
        }
        
        /* Chat message styling */
        .chat-message {
            padding: 12px 16px;
            border-radius: 8px;
            margin: 8px 0;
            word-wrap: break-word;
        }
        
        .chat-message.user {
            background-color: #667eea;
            color: white;
            margin-left: auto;
            width: fit-content;
            max-width: 70%;
        }
        
        .chat-message.assistant {
            background-color: #f3f4f6;
            color: #1f2937;
            width: fit-content;
            max-width: 70%;
        }
        
        /* Button styling */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(102, 126, 234, 0.4);
        }
        
        /* File uploader */
        .stFileUploader {
            border: 2px dashed #667eea;
            border-radius: 8px;
            padding: 20px;
        }
        
        /* Sidebar styling */
        .sidebar .sidebar-content {
            background-color: #f9fafb;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] button {
            background-color: #f3f4f6;
            border-radius: 8px;
            color: #6b7280;
            border: none;
            margin: 5px;
            padding: 10px 16px;
            font-weight: 600;
        }
        
        .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        /* Status indicators */
        .success-badge {
            background-color: #10b981;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }
        
        .warning-badge {
            background-color: #f59e0b;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }
        
        .error-badge {
            background-color: #ef4444;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }
        
        /* Section dividers */
        .section-divider {
            border-top: 2px solid #e5e7eb;
            margin: 30px 0;
        }
        
        /* Animations */
        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .fade-in {
            animation: fadeIn 0.5s ease-in;
        }
        
        /* Hide default Streamlit elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .viewerBadge_container__1QSob {visibility: hidden;}
        </style>
    """, unsafe_allow_html=True)

def page_header(title, subtitle="", icon=""):
    """Create a styled page header"""
    st.markdown(f"""
    <div class="page-header">
        <h1>{icon} {title}</h1>
        {f'<p>{subtitle}</p>' if subtitle else ''}
    </div>
    """, unsafe_allow_html=True)

def input_section(title):
    """Start an input section"""
    st.markdown(f"""
    <div class="input-section">
        <div class="input-section-title">{title}</div>
    """, unsafe_allow_html=True)

def card(content):
    """Create a styled card"""
    st.markdown(f'<div class="card">{content}</div>', unsafe_allow_html=True)

def success_badge(text):
    """Create a success badge"""
    st.markdown(f'<span class="success-badge">{text}</span>', unsafe_allow_html=True)

def warning_badge(text):
    """Create a warning badge"""
    st.markdown(f'<span class="warning-badge">{text}</span>', unsafe_allow_html=True)

def error_badge(text):
    """Create an error badge"""
    st.markdown(f'<span class="error-badge">{text}</span>', unsafe_allow_html=True)
