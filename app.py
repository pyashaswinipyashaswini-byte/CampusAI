
import os
import sys
import html
import streamlit as st
from datetime import datetime

# =========================================================
# 1. CONFIGURATION
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "src")
DOCUMENTS_DIR = os.path.join(BASE_DIR, "documents")

os.makedirs(DOCUMENTS_DIR, exist_ok=True)
sys.path.insert(0, SRC_DIR)

from rag_chain import generate_answer
from ingest import ingest_documents

st.set_page_config(
    page_title="CampusAI | Enterprise",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. ENTERPRISE DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

:root {
    --bg: #080D1A;
    --sidebar: #0E1628;
    --surface: #111C31;
    --surface2: #17243B;
    --border: #243451;
    --primary: #7965F2;
    --accent: #A99BFF;
    --text: #F1F4FC;
    --muted: #8997B1;
    --success: #45D6A0;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: Inter, "Segoe UI", sans-serif;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

[data-testid="stSidebar"] p {
    color: #A8B3C9;
}

.brand {
    font-size: 29px;
    font-weight: 850;
    letter-spacing: -1.5px;
    color: #FFFFFF;
}

.brand span {
    color: var(--accent);
}

.brand-description {
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--muted);
    margin-top: 5px;
}

.sidebar-heading {
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 800;
    color: #687894;
    margin: 25px 0 10px;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #BBC5D8;
    padding: 8px 5px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    color: white;
}

/* ---------- HEADINGS ---------- */

.eyebrow {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2.5px;
    color: var(--accent);
    margin-bottom: 12px;
}

.hero-title {
    font-size: clamp(34px, 4vw, 52px);
    line-height: 1.13;
    letter-spacing: -2px;
    font-weight: 800;
    color: #FFFFFF;
}

.gradient {
    background: linear-gradient(90deg, #A99BFF, #718EFF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.description {
    font-size: 14px;
    color: var(--muted);
    line-height: 1.8;
    max-width: 700px;
}

/* ---------- STATUS ---------- */

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 8px 13px;
    border-radius: 30px;
    background: rgba(69,214,160,.09);
    border: 1px solid rgba(69,214,160,.2);
    color: #6FE4B5;
    font-size: 11px;
    font-weight: 700;
}

/* ---------- METRIC CARDS ---------- */

.metric-card {
    background: linear-gradient(145deg, #17243B, #111B2F);
    border: 1px solid #293956;
    border-radius: 15px;
    padding: 21px;
    min-height: 140px;
    transition: .2s ease;
}

.metric-card:hover {
    border-color: #7667D8;
    transform: translateY(-2px);
}

.metric-icon {
    font-size: 22px;
    margin-bottom: 13px;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.metric-label {
    color: #91A0B9;
    font-size: 12px;
    margin-top: 5px;
}

/* ---------- CONTENT PANELS ---------- */

.panel {
    background: #111C31;
    border: 1px solid #253653;
    border-radius: 16px;
    padding: 23px;
}

.panel-title {
    font-size: 17px;
    font-weight: 750;
    color: #F1F4FC;
}

.panel-description {
    font-size: 12px;
    color: #8997B1;
    margin-top: 5px;
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    background: linear-gradient(110deg, #6854DA, #8069F4);
    color: white;
    border: 1px solid #8B7BFA;
    border-radius: 10px;
    min-height: 42px;
    font-size: 13px;
    font-weight: 650;
    transition: .2s ease;
}

.stButton > button:hover {
    background: linear-gradient(110deg, #7866EB, #927DFF);
    border-color: #A99BFF;
    color: white;
}

/* ---------- INPUTS ---------- */

.stTextInput input,
.stTextArea textarea {
    background: #101A2D !important;
    color: white !important;
    border: 1px solid #344460 !important;
    border-radius: 10px !important;
}

[data-testid="stChatInput"] {
    background: #142039;
    border: 1px solid #3A4B70;
    border-radius: 14px;
}

/* ---------- CHAT ---------- */

[data-testid="stChatMessage"] {
    background: #111C31;
    border: 1px solid #273956;
    border-radius: 15px;
    padding: 17px;
    margin-bottom: 12px;
}

/* ---------- FILE UPLOADER ---------- */

[data-testid="stFileUploader"] {
    background: #111C31;
    border: 1px dashed #596B94;
    border-radius: 13px;
    padding: 14px;
}

/* ---------- EXPANDERS ---------- */

[data-testid="stExpander"] {
    background: #111C31;
    border: 1px solid #283A58;
    border-radius: 12px;
}

/* ---------- TABLES AND TEXT ---------- */

[data-testid="stDataFrame"] {
    border: 1px solid #283A58;
    border-radius: 12px;
}

p, li {
    color: #D3DCEE;
}

hr {
    border-color: #253653;
}

.small-muted {
    color: #8493AD;
    font-size: 11px;
}

.document-row {
    background: #152139;
    border: 1px solid #2A3B59;
    border-radius: 10px;
    padding: 15px;
    margin: 8px 0;
}

.stAlert {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "page" not in st.session_state:
    st.session_state.page = "Overview"

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0


# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def get_documents():

    if not os.path.exists(DOCUMENTS_DIR):
        return []

    return [
        f for f in os.listdir(DOCUMENTS_DIR)
        if f.lower().endswith(".pdf")
        and os.path.isfile(os.path.join(DOCUMENTS_DIR, f))
    ]


def get_document_size(filename):

    path = os.path.join(DOCUMENTS_DIR, filename)

    if os.path.exists(path):
        return round(os.path.getsize(path) / 1024, 1)

    return 0


def metric_card(icon, value, label):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(eyebrow, title, subtitle):

    st.markdown(
        f'<div class="eyebrow">{eyebrow}</div>'
        f'<div class="hero-title">{title}</div>'
        f'<p class="description">{subtitle}</p>',
        unsafe_allow_html=True
    )


def show_sources(sources):

    if sources:

        with st.expander("📚  VIEW KNOWLEDGE SOURCES"):

            for source in sources:
                st.markdown(
                    f"📄 **{html.escape(str(source))}**"
                )


def ask_campus_ai(question):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    st.session_state.total_questions += 1

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base and generating response..."):

            try:

                result = generate_answer(question)

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)
                show_sources(sources)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                error_message = str(error)

                st.error(
                    "Unable to generate an answer. "
                    "Please check that Ollama is running and try again."
                )

                st.caption(error_message)


# =========================================================
# 5. SIDEBAR
# =========================================================

documents = get_documents()

with st.sidebar:

    st.markdown(
        '<div class="brand">Campus<span>AI</span></div>'
        '<div class="brand-description">ENTERPRISE KNOWLEDGE PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.divider()

    st.markdown(
        '<div class="sidebar-heading">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    pages = [
        "Overview",
        "AI Assistant",
        "Knowledge Base",
        "Conversations"
    ]

    selected_page = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.page),
        label_visibility="collapsed"
    )

    st.session_state.page = selected_page

    st.divider()

    st.markdown(
        '<div class="sidebar-heading">SYSTEM STATUS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="status-pill">● Local AI configuration</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.caption("AI MODEL")
    st.markdown("**Llama 3.2**")

    st.caption("EMBEDDING MODEL")
    st.markdown("**Nomic Embed Text**")

    st.caption("VECTOR DATABASE")
    st.markdown("**ChromaDB**")

    st.divider()

    st.markdown(
        f"📁 **{len(documents)}** PDF documents",
        unsafe_allow_html=True
    )

    if st.button("＋  New conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.page = "AI Assistant"
        st.rerun()

    st.write("")
    st.markdown(
        '<div class="small-muted">CAMPUSAI ENTERPRISE · 2026</div>',
        unsafe_allow_html=True
    )


# =========================================================
# 6. OVERVIEW DASHBOARD
# =========================================================

if st.session_state.page == "Overview":

    top1, top2 = st.columns([4, 1])

    with top1:
        page_header(
            "ENTERPRISE WORKSPACE / OVERVIEW",
            'Your university.<br><span class="gradient">One intelligent knowledge hub.</span>',
            "A centralized AI platform for discovering college information, "
            "exploring documents and receiving context-aware answers."
        )

    with top2:
        st.markdown(
            '<div class="status-pill">● LOCAL AI</div>',
            unsafe_allow_html=True
        )

    st.write("")
    st.write("")

    # Analytics cards

    a, b, c, d = st.columns(4)

    with a:
        metric_card("📄", len(documents), "PDF DOCUMENTS")

    with b:
        metric_card("💬", len([
            m for m in st.session_state.messages
            if m["role"] == "user"
        ]), "CURRENT SESSION QUESTIONS")

    with c:
        metric_card("🧠", "RAG", "RETRIEVAL ENGINE")

    with d:
        metric_card("⚡", "Local", "AI PROCESSING")

    st.write("")
    st.write("")

    left, right = st.columns([1.55, 1])

    with left:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Welcome to CampusAI</div>
            <div class="panel-description">
                Your intelligent university knowledge assistant.
            </div>
            <br>
            <h2 style="color:#FFFFFF;font-size:25px;">
                Find answers.<br>
                Understand your campus.
            </h2>
            <p style="color:#93A2BC;font-size:13px;line-height:1.8;">
                Ask questions in natural language. CampusAI searches
                your college knowledge base and generates answers
                using retrieved document information.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        if st.button("Open AI Assistant  →", use_container_width=True):
            st.session_state.page = "AI Assistant"
            st.rerun()

    with right:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Platform Architecture</div>
            <div class="panel-description">
                Your local AI technology stack
            </div>
            <br>
            <p>📑 <b>Document Processing</b><br>
            <span style="color:#91A0B9;font-size:12px;">PDF text extraction</span></p>
            <p>🧠 <b>Embedding Engine</b><br>
            <span style="color:#91A0B9;font-size:12px;">Nomic Embed Text</span></p>
            <p>🗄️ <b>Vector Storage</b><br>
            <span style="color:#91A0B9;font-size:12px;">ChromaDB</span></p>
            <p>✨ <b>Language Model</b><br>
            <span style="color:#91A0B9;font-size:12px;">Llama 3.2</span></p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("### Recent knowledge documents")

    if documents:

        for filename in documents[:5]:

            st.markdown(
                f"""
                <div class="document-row">
                    📄 &nbsp; <b>{html.escape(filename)}</b>
                    <span style="float:right;color:#8493AD;">
                        {get_document_size(filename)} KB
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.info("Your knowledge base is empty. Upload college PDFs to begin.")

    if st.button("Manage Knowledge Base  →"):
        st.session_state.page = "Knowledge Base"
        st.rerun()


# =========================================================
# 7. AI ASSISTANT
# =========================================================

elif st.session_state.page == "AI Assistant":

    page_header(
        "INTELLIGENT CONVERSATION",
        'Meet your <span class="gradient">CampusAI assistant.</span>',
        "Ask questions about your college. Get responses grounded in your uploaded documents."
    )

    st.write("")
    st.divider()

    if not st.session_state.messages:

        st.markdown(
            '<div style="text-align:center;padding:30px 10px 15px;">'
            '<div style="font-size:45px;">✦</div>'
            '<h2 style="color:#FFFFFF;">How can I help you today?</h2>'
            '<p style="color:#8997B1;">Choose a suggested topic or type your own question.</p>'
            '</div>',
            unsafe_allow_html=True
        )

        st.write("")

        q1, q2 = st.columns(2)

        with q1:

            if st.button("🎓  College information", use_container_width=True):
                st.session_state.pending_question = (
                    "What information is available about the college?"
                )

            if st.button("📝  Examination details", use_container_width=True):
                st.session_state.pending_question = (
                    "What examination information is available?"
                )

        with q2:

            if st.button("📋  Admission procedure", use_container_width=True):
                st.session_state.pending_question = (
                    "What admission information is available?"
                )

            if st.button("📅  Attendance requirements", use_container_width=True):
                st.session_state.pending_question = (
                    "What are the attendance requirements?"
                )

    # Display chat history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])
            show_sources(message.get("sources", []))

    question = st.chat_input(
        "Ask CampusAI anything about your university..."
    )

    if st.session_state.pending_question:

        question = st.session_state.pending_question
        st.session_state.pending_question = None

    if question:

        ask_campus_ai(question)
        st.rerun()


# =========================================================
# 8. KNOWLEDGE BASE MANAGEMENT
# =========================================================

elif st.session_state.page == "Knowledge Base":

    page_header(
        "KNOWLEDGE MANAGEMENT",
        'Your <span class="gradient">document library.</span>',
        "Manage university documents and build the knowledge base that powers CampusAI."
    )

    st.write("")
    st.divider()

    st.markdown("### Upload documents")

    st.markdown(
        '<p class="description">Add PDF documents containing college '
        'information, academic rules, admission details and more.</p>',
        unsafe_allow_html=True
    )

    uploaded_files = st.file_uploader(
        "Drag and drop PDF documents here",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can upload multiple PDF documents."
    )

    if uploaded_files:

        st.markdown("#### Selected documents")

        for uploaded_file in uploaded_files:

            st.markdown(
                f"📄 **{html.escape(uploaded_file.name)}** "
                f"<span style='color:#8493AD;'>"
                f"({uploaded_file.size / 1024:.1f} KB)</span>",
                unsafe_allow_html=True
            )

    if st.button("⚡  Upload and process knowledge base", use_container_width=True):

        if not uploaded_files:

            st.warning("Please select at least one PDF document.")

        else:

            try:

                for uploaded_file in uploaded_files:

                    filename = os.path.basename(uploaded_file.name)

                    file_path = os.path.join(
                        DOCUMENTS_DIR,
                        filename
                    )

                    with open(file_path, "wb") as file:
                        file.write(uploaded_file.getbuffer())

                with st.spinner(
                    "Extracting documents, generating embeddings and updating ChromaDB..."
                ):

                    ingest_documents()

                st.success("Knowledge base processed successfully!")
                st.rerun()

            except Exception as error:

                st.error(f"Document processing failed: {error}")

    st.write("")
    st.divider()

    st.markdown("### Stored documents")

    documents = get_documents()

    if documents:

        for index, filename in enumerate(documents, start=1):

            with st.container(border=True):

                c1, c2 = st.columns([4, 1])

                with c1:

                    st.markdown(f"**{index:02d}  📄 {filename}**")
                    st.caption(
                        f"PDF document · {get_document_size(filename)} KB"
                    )

                with c2:

                    st.markdown(
                        '<div class="status-pill">STORED</div>',
                        unsafe_allow_html=True
                    )

    else:

        st.info("No documents have been uploaded yet.")


# =========================================================
# 9. CONVERSATION HISTORY
# =========================================================

elif st.session_state.page == "Conversations":

    page_header(
        "CONVERSATION MANAGEMENT",
        'Your <span class="gradient">activity history.</span>',
        "Review the questions and AI responses from your current application session."
    )

    st.write("")
    st.divider()

    if st.session_state.messages:

        for index, message in enumerate(st.session_state.messages):

            role = (
                "YOU" if message["role"] == "user"
                else "CAMPUSAI"
            )

            with st.container(border=True):

                st.markdown(f"**{role}**")
                st.write(message["content"])

                if message.get("sources"):
                    show_sources(message["sources"])

        st.write("")

        if st.button("Clear conversation history", use_container_width=True):

            st.session_state.messages = []
            st.rerun()

    else:

        st.info(
            "No conversations in this session yet. "
            "Start a new conversation with CampusAI."
        )

        if st.button("Start chatting"):

            st.session_state.page = "AI Assistant"
            st.rerun()


# =========================================================
# 10. FOOTER
# =========================================================

st.markdown(
    """
    <br><br>
    <hr>
    <div style="text-align:center;color:#65748E;font-size:11px;">
        CAMPUSAI ENTERPRISE &nbsp; · &nbsp;
        POWERED BY RETRIEVAL AUGMENTED GENERATION
        <br><br>
        Built for intelligent university knowledge access.
    </div>
    """,
    unsafe_allow_html=True
)
