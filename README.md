# 🤖 AI Email Triage Agent

A multi-agent AI system that automatically reads emails, classifies them, extracts structured data, and saves everything to Airtable — built with LangGraph, Gmail API, and Groq LLM.

---

## 🎯 What It Does

- 📬 **Fetches unread emails** from Gmail automatically every 30 minutes
- 🧠 **Classifies each email** into one of three categories using AI:
  - `CV / Resume` — job applications
  - `Complaint` — customer issues
  - `Idea` — business suggestions
- 📊 **Extracts structured data** from each email using an LLM
- 💾 **Saves to Airtable** — each category goes into its own table
- ✅ **Marks emails as read** after processing to avoid duplicates

---

## 🏗️ Architecture

```
Gmail Inbox
    ↓
Classifier Agent        (LangGraph node — routes email to correct agent)
    ↓
┌───────────┬──────────────────┬─────────────┐
CV Agent    Complaint Agent    Ideas Agent
    ↓               ↓               ↓
Airtable        Airtable        Airtable
(CVs table) (Complaints table) (Ideas table)
```

Built using **LangGraph StateGraph** with conditional edges for dynamic routing between agents.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| LangGraph | Multi-agent orchestration & state management |
| LangChain | LLM integration layer |
| Groq (LLaMA 3) | Fast, free LLM for classification & extraction |
| Gmail API | Fetch & manage emails via OAuth 2.0 |
| Airtable API | Structured data storage |
| Python Schedule | Automatic polling every 30 minutes |

---

## 📁 Project Structure

```
email-agent/
├── main.py                  # Entry point + scheduler
├── .env                     # API keys (not committed)
├── requirements.txt
│
├── graph/
│   ├── state.py             # LangGraph TypedDict state
│   └── builder.py           # Graph wiring — nodes, edges, compile
│
├── agents/
│   ├── classifier.py        # Classifies email → cv/complaint/idea
│   ├── cv_agent.py          # Extracts CV data → Airtable
│   ├── complaint_agent.py   # Extracts complaint data → Airtable
│   └── idea_agent.py        # Extracts idea data → Airtable
│
├── tools/
│   ├── gmail.py             # Gmail API connector
│   ├── airtable.py          # Airtable API connector
│   └── credentials.json     # Google OAuth (not committed)
│
└── service/
    └── llm.py               # Groq LLM setup
```

---

## ⚙️ Setup & Installation

### 1. Clone the repo

```bash
git clone [https://github.com/abhaydv77/multi-agent-email-system.git]
cd multi-agent-email-system
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup environment variables

Create a `.env` file in the root:

```env
# Groq LLM
GROQ_API_KEY=your_groq_api_key

# Airtable
AIRTABLE_API_TOKEN=your_airtable_token
AIRTABLE_BASE_ID=appXXXXXXXXXXXXXX
AIRTABLE_CVS_TABLE=CVs
AIRTABLE_COMPLAINTS_TABLE=Complaints
AIRTABLE_IDEAS_TABLE=Ideas

# Gmail
GMAIL_CREDENTIALS_PATH=tools/credentials.json
GMAIL_TOKEN_PATH=tools/token.json
```

### 4. Setup Gmail API

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project → Enable **Gmail API**
3. Create **OAuth 2.0 credentials** → Download `credentials.json`
4. Place `credentials.json` in the `tools/` folder
5. Add your Gmail address as a **Test User** under OAuth consent screen

### 5. Setup Airtable

1. Create a new base called `EmailAgentDB`
2. Create 3 tables with these fields:

**CVs table:**
`Name`, `Email`, `Skills`, `Experience`, `Raw Email`, `Created At`

**Complaints table:**
`Customer Name`, `Issue`, `Urgency` (Low/Medium/High), `Raw Email`, `Created At`

**Ideas table:**
`Title`, `Description`, `Potential` (Low/Medium/High), `Raw Email`, `Created At`

3. Generate a **Personal Access Token** from Airtable Developer Hub with scopes:
   `data.records:read`, `data.records:write`, `schema.bases:read`

### 6. Get Groq API Key

Sign up at [console.groq.com](https://console.groq.com) — free tier is enough.

---

## 🚀 Run

```bash
python main.py
```

**First run:** A browser window will open for Gmail OAuth login. After allowing access, `token.json` is saved automatically — no login needed after that.

**Output:**
```
📬 Checking emails...
📧 Found 3 unread email(s). Processing...
--- Processing: Job Application - Python Developer ---
    Category: cv ✅
--- Processing: Very disappointed with your service ---
    Category: complaint ✅
--- Processing: Business idea suggestion ---
    Category: idea ✅
⏰ Scheduler running... (Ctrl+C to stop)
```

---

## 🔑 Key Concepts Used

**LangGraph StateGraph** — Shared state flows through all agents. Each node reads from and writes to the same `EmailState` TypedDict.

**Conditional Edges** — After classification, `add_conditional_edges()` dynamically routes to the correct specialist agent based on `state.category`.

**Single Responsibility** — Each agent does exactly one job. Classifier only classifies. CV agent only extracts CV data. Easy to debug, test, and extend.

**OAuth 2.0** — Gmail authentication uses token-based auth. First-time login via browser, subsequent runs use saved `token.json`.

---

## 🔮 Roadmap

- [ ] Slack notifications — alert CEO when high urgency complaint arrives
- [ ] Daily digest — end-of-day summary sent via email/Slack
- [ ] Streamlit dashboard — visual overview of all Airtable data
- [ ] Parallel processing — handle multiple emails simultaneously using LangGraph `Send()` API
- [ ] Confidence scoring — flag low-confidence classifications for manual review

---

## 🙋 Author

Built by **Abhay Yadav**
- GitHub: [@abhaydv77](https://github.com/abhaydv77)
- LinkedIn: (https://www.linkedin.com/in/abhaydv77/)

---

## 📄 License

MIT License — feel free to use and modify.
