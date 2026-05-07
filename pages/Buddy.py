# pyright: reportMissingImports=false
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import PIL.Image
from langdetect import detect
import sys
sys.path.append('..')

st.set_page_config(page_title="Gen-E | My Buddy", page_icon="💬", layout="wide")

# Custom CSS for modern buddy page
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
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    }
    
    .sidebar-section {
        background: linear-gradient(145deg, #1e293b, #334155);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #475569;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    /* Chat input area */
    .stChatInput {
        border-radius: 15px !important;
        border: 2px solid #667eea !important;
        background: #1e293b !important;
    }
    
    /* Chat messages */
    .stChatMessage {
        background: rgba(30, 41, 59, 0.6) !important;
        border-radius: 15px !important;
        border: 1px solid #334155 !important;
        padding: 15px !important;
        margin: 10px 0 !important;
        backdrop-filter: blur(10px);
    }
    
    /* Action buttons */
    .action-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 24px;
        border-radius: 10px;
        border: none;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .action-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Tips card */
    .tips-card {
        background: linear-gradient(145deg, #1e293b, #334155);
        padding: 25px;
        border-radius: 15px;
        border-left: 4px solid #667eea;
        margin: 20px 0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    
    .tips-card h3 {
        color: #a78bfa;
        font-size: 1.3em;
        margin-bottom: 15px;
        font-weight: 700;
    }
    
    .tips-card ul {
        color: #cbd5e1;
        line-height: 1.8;
    }
    
    .tips-card li {
        margin: 8px 0;
        font-size: 0.95em;
    }
    
    /* Feature badges */
    .feature-badge {
        display: inline-block;
        background: rgba(102, 126, 234, 0.2);
        color: #c4b5fd;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
        margin: 5px;
        border: 1px solid rgba(102, 126, 234, 0.3);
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
    
    /* Streamlit elements */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background: linear-gradient(145deg, #1e293b, #334155);
        border-radius: 15px;
        padding: 20px;
        border: 2px dashed #667eea;
    }
    
    /* Text elements */
    h1, h2, h3, h4, h5, h6 {
        color: #f1f5f9 !important;
    }
    
    p, li, span {
        color: #cbd5e1 !important;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #475569, transparent);
        margin: 30px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Load environment variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-2.5-flash')
model_vision = genai.GenerativeModel('gemini-2.5-flash')

if "chat_model" not in st.session_state:
    st.session_state.chat_model = model.start_chat(history=[])

if "chat_model_vision" not in st.session_state:
    st.session_state.chat_model_vision = genai.GenerativeModel('gemini-pro-vision')

if "instruction" not in st.session_state:
    st.session_state.instruction = "You are a helpful AI assistant."

if "messages" not in st.session_state:
    st.session_state.messages = []
    
if "messages_vision" not in st.session_state:
    st.session_state.messages_vision = []

try:
    from googletrans import Translator
except Exception:
    Translator = None

def language_translation(input_string, source_lan, target_lag):
    language = {'afrikaans': 'af', 'albanian': 'sq', 'amharic': 'am', 'arabic': 'ar', 'armenian': 'hy', 'azerbaijani': 'az', 'basque': 'eu', 'belarusian': 'be', 'bengali': 'bn', 'bosnian': 'bs', 'bulgarian': 'bg', 'catalan': 'ca', 'cebuano': 'ceb', 'chichewa': 'ny', 'chinese (simplified)': 'zh-cn', 'chinese (traditional)': 'zh-tw', 'corsican': 'co', 'croatian': 'hr', 'czech': 'cs', 'danish': 'da', 'dutch': 'nl', 'english': 'en', 'esperanto': 'eo', 'estonian': 'et', 'filipino': 'tl', 'finnish': 'fi', 'french': 'fr', 'frisian': 'fy', 'galician': 'gl', 'georgian': 'ka', 'german': 'de', 'greek': 'el', 'gujarati': 'gu', 'haitian creole': 'ht', 'hausa': 'ha', 'hawaiian': 'haw', 'hebrew': 'he', 'hindi': 'hi', 'hmong': 'hmn', 'hungarian': 'hu', 'icelandic': 'is', 'igbo': 'ig', 'indonesian': 'id', 'irish': 'ga', 'italian': 'it', 'japanese': 'ja', 'javanese': 'jw', 'kannada': 'kn', 'kazakh': 'kk', 'khmer': 'km', 'korean': 'ko', 'kurdish (kurmanji)': 'ku', 'kyrgyz': 'ky', 'lao': 'lo', 'latin': 'la', 'latvian': 'lv', 'lithuanian': 'lt', 'luxembourgish': 'lb', 'macedonian': 'mk', 'malagasy': 'mg', 'malay': 'ms', 'malayalam': 'ml', 'maltese': 'mt', 'maori': 'mi', 'marathi': 'mr', 'mongolian': 'mn', 'myanmar (burmese)': 'my', 'nepali': 'ne', 'norwegian': 'no', 'odia': 'or', 'pashto': 'ps', 'persian': 'fa', 'polish': 'pl', 'portuguese': 'pt', 'punjabi': 'pa', 'romanian': 'ro', 'russian': 'ru', 'samoan': 'sm', 'scots gaelic': 'gd', 'serbian': 'sr', 'sesotho': 'st', 'shona': 'sn', 'sindhi': 'sd', 'sinhala': 'si', 'slovak': 'sk', 'slovenian': 'sl', 'somali': 'so', 'spanish': 'es', 'sundanese': 'su', 'swahili': 'sw', 'swedish': 'sv', 'tajik': 'tg', 'tamil': 'ta', 'telugu': 'te', 'thai': 'th', 'turkish': 'tr', 'ukrainian': 'uk', 'urdu': 'ur', 'uyghur': 'ug', 'uzbek': 'uz', 'vietnamese': 'vi', 'welsh': 'cy', 'xhosa': 'xh', 'yiddish': 'yi', 'yoruba': 'yo', 'zulu': 'zu'}
    if Translator is None:
        return input_string
    googletrans_translator = Translator()
    googletrans_result = googletrans_translator.translate(input_string, src="auto", dest=target_lag)
    return googletrans_result.text


def handle_text_prompt(prompt):
    st.chat_message("user", avatar="👤").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    safety_ratings = {
        'HARM_CATEGORY_SEXUALLY_EXPLICIT': 'block_none',
        'HARM_CATEGORY_HATE_SPEECH': 'block_none',
        'HARM_CATEGORY_HARASSMENT': 'block_none',
        'HARM_CATEGORY_DANGEROUS_CONTENT': 'block_none'
    }

    chat = st.session_state.chat_model

    with st.spinner('🤔 Thinking...'):
        try:
            response = chat.send_message(
                st.session_state.instruction + '\n' + "now my Question is " + prompt,
                stream=True,
                safety_settings=safety_ratings
            )

            store_data = ""
            with st.chat_message("assistant", avatar="🤖"):
                message_placeholder = st.empty()
                for chunk in response:
                    result = chunk.text
                    store_data += result
                    message_placeholder.markdown(store_data)

            st.session_state.messages.append({"role": "assistant", "content": store_data})
        except Exception:
            with st.chat_message("assistant", avatar="🤖"):
                try:
                    chat.rewind()
                except (IndexError, ValueError):
                    pass
                des_lang = detect(prompt)
                prompt_translated = language_translation(prompt, 'source_lan', 'english')
                response = chat.send_message(
                    st.session_state.instruction + '\n' + "now my Question is " + prompt_translated,
                    stream=True,
                    safety_settings=safety_ratings
                )

                store_data = ""
                message_placeholder = st.empty()
                for chunk in response:
                    result = chunk.text
                    result_translated = language_translation(result, 'english', des_lang)
                    store_data += result_translated
                    message_placeholder.markdown(store_data)

            st.session_state.messages.append({"role": "assistant", "content": store_data})


def handle_prompt(prompt, img_upload):
    if img_upload is None:
        handle_text_prompt(prompt)
        return

    st.chat_message("user", avatar="👤").markdown(prompt)
    st.session_state.messages_vision.append({"role": "user", "content": prompt})

    img = PIL.Image.open(img_upload)

    with st.chat_message("assistant", avatar="🤖"):
        col_img, col_text = st.columns([1, 2])
        with col_img:
            st.image(img, use_container_width=True)

        with col_text:
            with st.spinner('🔍 Analyzing image...'):
                try:
                    response = model_vision.generate_content([prompt, img], stream=True)
                    response.resolve()

                    store_data = ""
                    message_placeholder = st.empty()
                    for chunk in response:
                        result = chunk.text
                        store_data += result
                        message_placeholder.markdown(store_data)

                    st.session_state.messages_vision.append({"role": "assistant", "content": store_data})

                except Exception:
                    st.error("❌ Could not analyze image. Please try again.")
                    st.markdown("_Unable to process image. Please check the image format and try again._")

# Page Header
st.markdown("""
<div class="buddy-header">
    <h1>💬 My Buddy</h1>
    <p>Your Intelligent AI Assistant</p>
    <div class="sub-text">Powered by Google Generative AI • Multi-Purpose Intelligence</div>
    <div>
        <span class="feature-badge">Chat & Conversations</span>
        <span class="feature-badge">Image Analysis</span>
        <span class="feature-badge">Multi-Language</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.markdown("### 📸 Image Analysis")
    st.markdown("Upload an image to analyze it with AI")
    img_upload = st.file_uploader(label='Choose an image', type=['jpg', 'jpeg', 'png', 'gif'], label_visibility="collapsed")
    
    if img_upload:
        st.success("✅ Image loaded successfully!")
        st.image(img_upload, caption="Uploaded Image", use_container_width=True)

# Main Chat Area
# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])

for message in st.session_state.messages_vision:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("💭 What's on your mind?"):
    handle_prompt(prompt, img_upload)
