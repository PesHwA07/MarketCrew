# Marketing Intelligence System 🧠💼

An AI-powered, multi-agent application that automatically generates deep **Market Research Analysis** and **Strategic Growth Playbooks** for brands. It has been rebuilt using **CrewAI** to separate complex reasoning into distinct, specialized agent personas.

---

## 🏗️ Architecture & Process Flow

This application is built with an **asynchronous job processing architecture** to handle long-running agent tasks without blocking the web interface.

1. **User Input:** The user fills out a brand details form (Industry, Stage, Target Audience, Competitors, etc.).
2. **Job Orchestration:** `app.py` receives the POST request and instantly spawns a background thread via `job_manager.py`, returning a unique `job_id` to the client.
3. **Multi-Agent Crew Execution:** The CrewAI pipeline kicks off, running four sequential AI agents (see below).
4. **Live Polling:** The frontend polls `GET /status/<job_id>` to stream the live `current_step` of the AI agents to the user.
5. **PDF Generation:** Once the agents conclude their research and strategy drafting, the backend triggers `utils/pdf_generator.py` (via ReportLab) to produce beautifully formatted PDF reports.

---

## 🤖 The Agents (The Crew)

Instead of a single massive LLM prompt, the reasoning is split into a **sequential CrewAI pipeline**:

| Agent | Persona | Responsibility |
|---|---|---|
| **Market Intel Agent** | Web Researcher | Uses the DuckDuckGo search tool to pull live market trends, competitor complaints (Reddit/Trustpilot), and winning industry tactics. |
| **Financial Analyst** | Financial Expert | Classifies the business archetype (e.g., SAAS_TECH, D2C_CONSUMABLE) and attaches realistic margin, CAC, and churn benchmarks. |
| **Market Analyst** | Market Researcher | Consumes the intel and financial benchmarks to write a deep SWOT analysis and brand health diagnostic. |
| **Strategy Agent** | Chief Strategy Officer | Reads the market analysis and formulates a 3-phase strategic execution playbook to exploit competitor gaps. |

---

## 🛠️ Tech Stack

- **Backend / API:** [Flask](https://flask.palletsprojects.com/)
- **Multi-Agent Framework:** [CrewAI](https://crewai.com/)
- **LLM Inference Engine:** [Groq](https://groq.com/) (using `llama-3.3-70b-versatile` natively via CrewAI's LiteLLM integration)
- **Live Web Intel:** [DuckDuckGo Search](https://pypi.org/project/duckduckgo-search/) (`duckduckgo-search` library)
- **PDF Generation:** [ReportLab](https://pypi.org/project/reportlab/)
- **Async Handling:** Standard Python `threading` (In-memory job store)

---

## 📂 Project Structure

```text
├── app.py                 # Flask server and API endpoints (/submit, /status, /download)
├── job_manager.py         # In-memory async job store and thread runner
├── crew/                  # CrewAI Domain Logic
│   ├── agents.py          # LLM Agent persona definitions
│   ├── tasks.py           # Task directives for the agents
│   ├── tools.py           # Custom CrewAI @tools (e.g., Web Search)
│   └── crew_runner.py     # Orchestrator to assemble the crew sequence
├── utils/                 
│   └── pdf_generator.py   # ReportLab PDF building logic
├── templates/             # HTML Frontend views
├── output/                # Directory where final PDF reports are saved
├── requirements.txt       # Python dependencies
└── .env                   # Environment keys (GROQ_API_KEY)
```

---

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/PesHwA07/MarketCrew.git
cd MarketCrew
```

### 2. Install dependencies
Ensure you are using Python 3.10+. It is highly recommended to use a virtual environment:
```bash
python -m venv venv

# On Windows:
.\venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Environment Variables
Copy the example environment file and add your API keys:
```bash
cp .env.example .env
```
- Obtain a free API key from [Groq Console](https://console.groq.com/).
- Add it to your `.env` file as `GROQ_API_KEY=your_key_here`.

### 4. Run the application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser to generate a report!

## Frontend Design
This project uses Tailwind CSS via CDN for styling and TomSelect for custom dropdowns.
