import streamlit as st
from PyPDF2 import PdfReader
import os
import json
import csv
import io
import re
from datetime import datetime
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted
from dotenv import load_dotenv
import sys

MISSING_DEPS = None
try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_google_genai import GoogleGenerativeAIEmbeddings
    from langchain_community.vectorstores import FAISS
    from langchain_google_genai import ChatGoogleGenerativeAI
except ModuleNotFoundError as exc:
    MISSING_DEPS = str(exc)
sys.path.append('..')

st.set_page_config(page_title="Gen-E | Docx AI", page_icon="📄", layout="wide")

if MISSING_DEPS:
    st.error(f"Docx AI dependencies are missing: {MISSING_DEPS}. Install requirements and restart the app.")
    st.stop()

# Custom CSS for modern Docx AI page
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

load_dotenv()
os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_pdf_text(docs):
    text = ''
    for pdf in docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    chunks = text_splitter.split_text(text)
    return chunks

def get_vector_store(text_chunks):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local("faiss_index")

def build_prompt(context, question):
    prompt_template = """You should act like a natural bot to answer open-ended questions.
    - Response should be professional and gentle
    - Use points structure in response
    - Make a Bold headline from query always
    - If user query is open-ended, act as a normal conversation chatbot
    - Provide relevant source links
    - Add relevant queries as "Suggested Questions"
    - Remember all context provided by users

    Context:\n{context}
    Question:\n{question}

    Answer:
    """
    return prompt_template.format(context=context, question=question)

def build_context_from_docs(docs, max_chars=12000):
    if not docs:
        return ""
    buffer = []
    total = 0
    for doc in docs:
        chunk = getattr(doc, "page_content", "") or ""
        if total + len(chunk) > max_chars:
            break
        buffer.append(chunk)
        total += len(chunk)
    return "\n\n".join(buffer)

def user_input(user_question):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    docs = new_db.similarity_search(user_question)
    context = build_context_from_docs(docs)
    prompt = build_prompt(context, user_question)
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
    result = model.invoke(prompt)
    if hasattr(result, "content"):
        return result.content
    return str(result)

def get_insights_store_path():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    store_dir = os.path.join(base_dir, "documents")
    os.makedirs(store_dir, exist_ok=True)
    return os.path.join(store_dir, "docx_insights.json")

def load_insights():
    path = get_insights_store_path()
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except Exception:
        return []

def save_insights(items):
    path = get_insights_store_path()
    with open(path, "w", encoding="utf-8") as file:
        json.dump(items, file, ensure_ascii=True, indent=2)

def build_context_from_chunks(chunks, max_chars=12000):
    if not chunks:
        return ""
    buffer = []
    total = 0
    for chunk in chunks:
        if total + len(chunk) > max_chars:
            break
        buffer.append(chunk)
        total += len(chunk)
    return "\n\n".join(buffer)

def parse_json_response(raw_text):
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    try:
        return json.loads(cleaned)
    except Exception:
        return {
            "tldr": "",
            "summary": raw_text.strip(),
            "action_items": [],
            "decisions": [],
            "risks": [],
            "glossary": [],
            "key_quotes": [],
            "next_questions": [],
        }

def generate_brief(context, style, include_sections):
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        sections = ", ".join([key for key, value in include_sections.items() if value])
        prompt = f"""Return ONLY valid JSON.
Keys: tldr, summary, action_items, decisions, risks, glossary, key_quotes, next_questions.
Rules:
- tldr and summary are strings.
- action_items, decisions, risks, glossary, key_quotes, next_questions are arrays of strings.
- If a section is not requested, return an empty string or empty array for it.
- Keep each item short and actionable.

Style: {style}
Requested sections: {sections}

Context:
{context}
"""
        response = model.generate_content(prompt)
        return parse_json_response(response.text if response else "")
    except ResourceExhausted:
        st.error("🚫 **Gemini API Quota Exceeded**")
        st.warning(
            "You've reached the free tier limit (20 requests/day). Options:\n"
            "1. **Upgrade to Paid Plan** - Remove daily limits\n"
            "2. **Wait** - Quotas reset daily\n"
            "3. **Manage billing** - https://ai.google.dev/pricing"
        )
        return {
            "tldr": "API quota exceeded. Please upgrade or try again tomorrow.",
            "summary": "",
            "action_items": [],
            "decisions": [],
            "risks": [],
            "glossary": [],
            "key_quotes": [],
            "next_questions": [],
        }

def slugify(text):
    cleaned = re.sub(r"[^a-zA-Z0-9\s-]", "", text or "")
    cleaned = re.sub(r"\s+", "-", cleaned.strip().lower())
    return cleaned or "docx-brief"

def brief_to_markdown(title, tags, created_at, brief):
    lines = [f"# {title}"]
    if created_at:
        lines.append(f"**Created:** {created_at}")
    if tags:
        lines.append(f"**Tags:** {', '.join(tags)}")
    lines.append("")

    def add_section(label, content):
        lines.append(f"## {label}")
        if isinstance(content, list):
            if content:
                lines.extend([f"- {item}" for item in content])
            else:
                lines.append("_")
        else:
            lines.append(content or "_")
        lines.append("")

    add_section("TL;DR", brief.get("tldr", ""))
    add_section("Summary", brief.get("summary", ""))
    add_section("Action Items", brief.get("action_items", []))
    add_section("Decisions", brief.get("decisions", []))
    add_section("Risks", brief.get("risks", []))
    add_section("Glossary", brief.get("glossary", []))
    add_section("Key Quotes", brief.get("key_quotes", []))
    add_section("Next Questions", brief.get("next_questions", []))
    return "\n".join(lines).strip() + "\n"

def brief_to_csv(title, tags, created_at, brief):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["section", "item"])
    writer.writerow(["meta", f"title: {title}"])
    if created_at:
        writer.writerow(["meta", f"created_at: {created_at}"])
    if tags:
        writer.writerow(["meta", f"tags: {', '.join(tags)}"])

    def write_section(label, content):
        if isinstance(content, list):
            if content:
                for item in content:
                    writer.writerow([label, item])
            else:
                writer.writerow([label, ""]) 
        else:
            writer.writerow([label, content or ""]) 

    write_section("tldr", brief.get("tldr", ""))
    write_section("summary", brief.get("summary", ""))
    write_section("action_items", brief.get("action_items", []))
    write_section("decisions", brief.get("decisions", []))
    write_section("risks", brief.get("risks", []))
    write_section("glossary", brief.get("glossary", []))
    write_section("key_quotes", brief.get("key_quotes", []))
    write_section("next_questions", brief.get("next_questions", []))
    return output.getvalue()

# Page Header
st.markdown("""
<div class="buddy-header">
    <h1>📄 Docx AI</h1>
    <p>Smart Document Analysis</p>
    <div class="sub-text">Powered by Google Generative AI • Advanced Insights</div>
    <div>
        <span class="feature-badge">PDF Analysis</span>
        <span class="feature-badge">AI Q&A</span>
        <span class="feature-badge">Smart Search</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages_document" not in st.session_state:
    st.session_state.messages_document = []

if "docx_raw_text" not in st.session_state:
    st.session_state.docx_raw_text = ""

if "docx_chunks" not in st.session_state:
    st.session_state.docx_chunks = []

if "docx_latest_brief" not in st.session_state:
    st.session_state.docx_latest_brief = None

# Sidebar for document upload
with st.sidebar:
    st.markdown("### 📤 Upload Documents")
    st.markdown("Upload PDF files to analyze with AI")
    
    pdf_docs = st.file_uploader(
        "Choose PDF files",
        accept_multiple_files=True,
        type=['pdf'],
        label_visibility="collapsed"
    )
    
    if pdf_docs:
        st.success(f"✅ {len(pdf_docs)} file(s) loaded!")
    
    st.markdown("---")
    
    # Process button
    if st.button("🚀 Process Documents", use_container_width=True, type="primary"):
        if pdf_docs:
            with st.spinner("⏳ Processing documents..."):
                try:
                    raw_text = get_pdf_text(pdf_docs)
                    text_chunks = get_text_chunks(raw_text)
                    st.session_state.docx_raw_text = raw_text
                    st.session_state.docx_chunks = text_chunks
                    get_vector_store(text_chunks)
                    st.success(f"✅ Documents processed!")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        else:
            st.warning("⚠️ Please upload PDF files first")

# Insight Studio
st.markdown("## ⚡ Insight Studio")
st.caption("Build executive briefs, action items, and decision trackers from your PDFs.")

tabs = st.tabs(["Brief Builder", "Saved Briefs"])
with tabs[0]:
    if not st.session_state.docx_chunks:
        st.info("Process documents to unlock the brief builder.")
    else:
        col_left, col_right = st.columns([1.1, 1])
        with col_left:
            brief_style = st.selectbox(
                "Brief style",
                ["Executive", "Technical", "Study Notes", "Investor"],
                index=0
            )
            include_actions = st.checkbox("Action items", value=True)
            include_decisions = st.checkbox("Decisions", value=True)
            include_risks = st.checkbox("Risks", value=True)
            include_glossary = st.checkbox("Glossary", value=False)
            include_quotes = st.checkbox("Key quotes", value=False)
            include_questions = st.checkbox("Next questions", value=True)

            if st.button("✨ Generate Brief", type="primary"):
                context = build_context_from_chunks(st.session_state.docx_chunks)
                if not context.strip():
                    st.warning("No text available. Please re-process the documents.")
                else:
                    with st.spinner("Building your brief..."):
                        include_sections = {
                            "action_items": include_actions,
                            "decisions": include_decisions,
                            "risks": include_risks,
                            "glossary": include_glossary,
                            "key_quotes": include_quotes,
                            "next_questions": include_questions,
                        }
                        st.session_state.docx_latest_brief = generate_brief(
                            context,
                            brief_style,
                            include_sections
                        )

        with col_right:
            brief = st.session_state.docx_latest_brief
            if brief:
                st.subheader("TL;DR")
                st.markdown(brief.get("tldr", "") or "_")
                st.subheader("Summary")
                st.markdown(brief.get("summary", "") or "_")

                def render_list(items):
                    if items:
                        st.markdown("\n".join([f"- {item}" for item in items]))
                    else:
                        st.caption("No items yet.")

                st.subheader("Action Items")
                render_list(brief.get("action_items", []))
                st.subheader("Decisions")
                render_list(brief.get("decisions", []))
                st.subheader("Risks")
                render_list(brief.get("risks", []))
                st.subheader("Glossary")
                render_list(brief.get("glossary", []))
                st.subheader("Key Quotes")
                render_list(brief.get("key_quotes", []))
                st.subheader("Next Questions")
                render_list(brief.get("next_questions", []))

                st.markdown("---")
                title = st.text_input("Save as", value="")
                tags_input = st.text_input("Tags (comma separated)", value="brief,docx")
                if st.button("💾 Save Brief"):
                    if not title.strip():
                        st.warning("Please add a title before saving.")
                    else:
                        items = load_insights()
                        items.insert(0, {
                            "id": datetime.utcnow().isoformat(),
                            "title": title.strip(),
                            "tags": [tag.strip() for tag in tags_input.split(",") if tag.strip()],
                            "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
                            "brief": brief,
                        })
                        save_insights(items)
                        st.success("Brief saved to documents/docx_insights.json")
            else:
                st.info("Generate a brief to preview and save it here.")

with tabs[1]:
    items = load_insights()
    if not items:
        st.info("No saved briefs yet. Generate one in the Brief Builder tab.")
    else:
        labels = [f"{item.get('title', 'Untitled')} • {item.get('created_at', '')}" for item in items]
        selected_label = st.selectbox("Select a brief", labels)
        selected_index = labels.index(selected_label)
        selected_item = items[selected_index]
        selected_brief = selected_item.get("brief", {})

        st.subheader(selected_item.get("title", "Untitled"))
        if selected_item.get("tags"):
            st.caption("Tags: " + ", ".join(selected_item.get("tags", [])))

        st.markdown("**TL;DR**")
        st.markdown(selected_brief.get("tldr", "") or "_")
        st.markdown("**Summary**")
        st.markdown(selected_brief.get("summary", "") or "_")

        def render_saved_list(items_list):
            if items_list:
                st.markdown("\n".join([f"- {item}" for item in items_list]))
            else:
                st.caption("No items yet.")

        st.markdown("**Action Items**")
        render_saved_list(selected_brief.get("action_items", []))
        st.markdown("**Decisions**")
        render_saved_list(selected_brief.get("decisions", []))
        st.markdown("**Risks**")
        render_saved_list(selected_brief.get("risks", []))
        st.markdown("**Glossary**")
        render_saved_list(selected_brief.get("glossary", []))
        st.markdown("**Key Quotes**")
        render_saved_list(selected_brief.get("key_quotes", []))
        st.markdown("**Next Questions**")
        render_saved_list(selected_brief.get("next_questions", []))

        st.markdown("---")
        export_col_md, export_col_csv = st.columns([1, 1])
        export_title = selected_item.get("title", "Untitled")
        export_tags = selected_item.get("tags", [])
        export_created = selected_item.get("created_at", "")
        export_base = slugify(export_title)
        with export_col_md:
            st.download_button(
                "⬇️ Export Markdown",
                data=brief_to_markdown(export_title, export_tags, export_created, selected_brief),
                file_name=f"{export_base}.md",
                mime="text/markdown"
            )
        with export_col_csv:
            st.download_button(
                "⬇️ Export CSV",
                data=brief_to_csv(export_title, export_tags, export_created, selected_brief),
                file_name=f"{export_base}.csv",
                mime="text/csv"
            )

        if st.button("🗑 Delete selected brief", type="secondary"):
            items.pop(selected_index)
            save_insights(items)
            st.success("Brief deleted.")
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

# Main Chat Area
# Display chat messages from history
for message in st.session_state.messages_document:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "📄"):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("🔍 Ask a question about your documents...", key="doc_chat_input"):
    st.chat_message("user", avatar="👤").markdown(prompt)
    st.session_state.messages_document.append({"role": "user", "content": prompt})
    
    with st.spinner('🔍 Analyzing documents...'):
        try:
            response = user_input(prompt)
            with st.chat_message("assistant", avatar="📄"):
                st.markdown(response)
            st.session_state.messages_document.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error("❌ Please upload and process documents first.")
