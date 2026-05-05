# 🎓 CampusAI Chatbot

A beautiful campus assistant chatbot built with **Python + Streamlit + Groq API** (free tier).

---

## 📁 Project Structure

```
campus_chatbot/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 🚀 Quick Start (Local)

### 1. Clone / download the files
Place all files in a folder called `campus_chatbot/`.

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get a FREE Groq API key
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Navigate to **API Keys** → **Create API Key**
4. Copy your key (starts with `gsk_...`)

### 5. Run the app
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## ☁️ Deploy to Streamlit Cloud (Free Hosting)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "Initial campus chatbot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/campus-chatbot.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click **New app**
4. Select your repository → branch `main` → file `app.py`
5. Click **Deploy**

### Step 3 — Add your API key as a Secret
In the Streamlit Cloud dashboard:
1. Go to **Settings → Secrets**
2. Add:
```toml
GROQ_API_KEY = "gsk_your_key_here"
```

> **Note:** When deploying with secrets, update `app.py` to also read from
> `st.secrets["GROQ_API_KEY"]` as a fallback so users don't need to paste the key manually.

---

## 🤖 Available Models (all free on Groq)

| Model | Speed | Best For |
|-------|-------|----------|
| `llama-3.3-70b-versatile` | Fast | General Q&A (default) |
| `llama-3.1-8b-instant` | Very fast | Quick responses |
| `mixtral-8x7b-32768` | Fast | Long context |
| `gemma2-9b-it` | Fast | Concise answers |

---

## ✏️ Customisation

### Change the university name / branding
Edit the `CAMPUS_SYSTEM_PROMPT` in `app.py` and update the hero header HTML.

### Add more quick-topic buttons
Edit the `topics` dictionary in `app.py`:
```python
topics = {
    "🧪 Lab Booking": "How do I book a lab session?",
    ...
}
```

### Persist chat history
For multi-session history, integrate a lightweight database like SQLite or
Streamlit's `st.session_state` with browser `localStorage` via a custom component.

---

## 📄 License
MIT — free to use and modify for your campus.
