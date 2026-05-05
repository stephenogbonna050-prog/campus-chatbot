import streamlit as st
from groq import Groq
import time

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Campus AI Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* Global */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Hide default Streamlit header */
#MainMenu, footer, header { visibility: hidden; }

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29 0%, #141428 50%, #1a1a3e 100%);
    color: #e8e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.04);
    border-right: 1px solid rgba(255,255,255,0.08);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

/* Hero header */
.hero-header {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}
.hero-header h1 {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
}
.hero-header p {
    color: rgba(255,255,255,0.45);
    font-size: 1rem;
    font-weight: 300;
}

/* Chat messages */
.chat-user {
    display: flex;
    justify-content: flex-end;
    margin: 0.75rem 0;
}
.chat-user .bubble {
    background: linear-gradient(135deg, #7c3aed, #4f46e5);
    color: #fff;
    padding: 0.85rem 1.2rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 70%;
    font-size: 0.95rem;
    line-height: 1.6;
    box-shadow: 0 4px 20px rgba(124,58,237,0.35);
}

.chat-bot {
    display: flex;
    justify-content: flex-start;
    margin: 0.75rem 0;
    align-items: flex-start;
    gap: 0.75rem;
}
.chat-bot .avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #34d399, #60a5fa);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
    box-shadow: 0 0 12px rgba(52,211,153,0.4);
}
.chat-bot .bubble {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    color: #e8e8f0;
    padding: 0.85rem 1.2rem;
    border-radius: 4px 18px 18px 18px;
    max-width: 70%;
    font-size: 0.95rem;
    line-height: 1.6;
    backdrop-filter: blur(10px);
}

/* Quick-topic pills */
.topic-pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 1rem 0;
    justify-content: center;
}

/* Input box override */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 12px !important;
    color: #e8e8f0 !important;
    padding: 0.75rem 1rem !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextInput > div > div > input:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 2px rgba(124,58,237,0.3) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(124,58,237,0.45) !important;
}

/* Sidebar section labels */
.sidebar-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.35);
    margin: 1.2rem 0 0.5rem;
}

/* Metric cards */
.metric-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 0.8rem 1rem;
    text-align: center;
    margin: 0.3rem 0;
}
.metric-card .val {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #a78bfa;
}
.metric-card .lbl {
    font-size: 0.75rem;
    color: rgba(255,255,255,0.4);
}

/* Divider */
.soft-divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.07);
    margin: 1rem 0;
}

/* Scrollable chat area */
.chat-scroll {
    max-height: 60vh;
    overflow-y: auto;
    padding: 0.5rem 0.5rem 1rem;
    scrollbar-width: thin;
    scrollbar-color: rgba(124,58,237,0.4) transparent;
}
</style>
""", unsafe_allow_html=True)


# ── Campus system prompt ──────────────────────────────────────────────────────
CAMPUS_SYSTEM_PROMPT = """You are CampusAI, a friendly and knowledgeable virtual assistant for a university campus. You help students, faculty, and visitors with:

- **Admissions & Registration**: application deadlines, course registration, enrollment procedures
- **Academic Support**: study tips, library resources, tutoring, academic calendars
- **Campus Facilities**: locations of buildings, cafeteria hours, gym, health center, library
- **Student Life**: clubs, events, housing, scholarships, financial aid
- **IT & Tech Support**: campus WiFi, student email, learning management systems (LMS)
- **Policies & Rules**: academic integrity, attendance policies, examination guidelines
- **Career Services**: internships, job fairs, resume help, alumni network

Always be warm, concise, and helpful. If you don't have specific information about the campus, provide general guidance and suggest visiting the relevant office. Format responses with bullet points or numbered lists when listing multiple items. Keep answers focused and under 200 words unless more detail is truly needed."""


# ── Groq client setup ─────────────────────────────────────────────────────────
@st.cache_resource
def get_groq_client(api_key: str):
    return Groq(api_key=api_key)


def chat_with_groq(client, messages: list, model: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=512,
        temperature=0.7,
    )
    return response.choices[0].message.content


# ── Session state init ────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []          # chat history (role/content dicts)
if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0
if "groq_api_key" not in st.session_state:
    st.session_state.groq_api_key = ""


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-label">🔑 API Configuration</p>', unsafe_allow_html=True)
    api_key_input = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        value=st.session_state.groq_api_key,
        help="Get your free key at console.groq.com",
    )
    if api_key_input:
        st.session_state.groq_api_key = api_key_input

    st.markdown('<p class="sidebar-label">🤖 Model</p>', unsafe_allow_html=True)
    model_choice = st.selectbox(
        "Select Model",
        options=[
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
        ],
        index=0,
        label_visibility="collapsed",
    )

    st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)
    st.markdown('<p class="sidebar-label">📊 Session Stats</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="val">{st.session_state.total_questions}</div>
            <div class="lbl">Questions</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="val">{len(st.session_state.messages)}</div>
            <div class="lbl">Messages</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)
    st.markdown('<p class="sidebar-label">⚙️ Actions</p>', unsafe_allow_html=True)
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.total_questions = 0
        st.rerun()

    st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:0.75rem; color:rgba(255,255,255,0.25); line-height:1.6;">
    Powered by <b style="color:#a78bfa">Groq</b> — free tier available.<br>
    Get your key at <code>console.groq.com</code>
    </div>
    """, unsafe_allow_html=True)


# ── Main area ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-header">
  <h1>🎓 CampusAI Assistant</h1>
  <p>Your intelligent guide to everything on campus — available 24/7</p>
</div>
""", unsafe_allow_html=True)

# Quick topic buttons
topics = {
    "📋 Admissions": "What are the steps to apply for admission?",
    "📚 Library": "What are the library opening hours and resources?",
    "💰 Financial Aid": "How do I apply for scholarships or financial aid?",
    "🏠 Housing": "Tell me about on-campus housing options.",
    "🗓️ Academic Calendar": "When are the exam periods and semester dates?",
    "💼 Career Services": "How can career services help me find an internship?",
}

cols = st.columns(len(topics))
for col, (label, prompt) in zip(cols, topics.items()):
    with col:
        if st.button(label, use_container_width=True, key=f"topic_{label}"):
            st.session_state["prefill"] = prompt

st.markdown('<hr class="soft-divider">', unsafe_allow_html=True)

# ── Chat display ──────────────────────────────────────────────────────────────
chat_html = '<div class="chat-scroll">'
if not st.session_state.messages:
    chat_html += """
    <div style="text-align:center; padding:3rem 1rem; color:rgba(255,255,255,0.25);">
        <div style="font-size:3rem; margin-bottom:1rem;">💬</div>
        <p style="font-family:'Syne',sans-serif; font-size:1rem;">
            Ask me anything about campus life!
        </p>
    </div>"""
else:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_html += f"""
            <div class="chat-user">
                <div class="bubble">{msg["content"]}</div>
            </div>"""
        else:
            content = msg["content"].replace("\n", "<br>")
            chat_html += f"""
            <div class="chat-bot">
                <div class="avatar">🎓</div>
                <div class="bubble">{content}</div>
            </div>"""
chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)

# ── Input form ────────────────────────────────────────────────────────────────
prefill_val = st.session_state.pop("prefill", "")

with st.container():
    col_input, col_send = st.columns([5, 1])
    with col_input:
        user_input = st.text_input(
            "Message",
            value=prefill_val,
            placeholder="Ask about courses, campus facilities, deadlines…",
            label_visibility="collapsed",
            key="chat_input",
        )
    with col_send:
        send_clicked = st.button("Send ➤", use_container_width=True)

# ── Handle submission ─────────────────────────────────────────────────────────
if (send_clicked or prefill_val) and user_input.strip():
    if not st.session_state.groq_api_key:
        st.error("⚠️ Please enter your Groq API key in the sidebar to continue.")
    else:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input.strip()})
        st.session_state.total_questions += 1

        # Build messages list for API
        api_messages = [{"role": "system", "content": CAMPUS_SYSTEM_PROMPT}] + \
                       st.session_state.messages

        # Call Groq
        with st.spinner("CampusAI is thinking…"):
            try:
                client = get_groq_client(st.session_state.groq_api_key)
                reply = chat_with_groq(client, api_messages, model_choice)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                err = str(e)
                if "invalid_api_key" in err.lower() or "authentication" in err.lower():
                    st.error("❌ Invalid API key. Check your Groq key in the sidebar.")
                else:
                    st.error(f"❌ Error: {err}")

        st.rerun()
