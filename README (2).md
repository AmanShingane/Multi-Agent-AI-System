# 🔬 Multi-Agent AI Research System

A **LangChain-powered multi-agent pipeline** that autonomously searches the web, scrapes content, writes structured research reports, and critically evaluates them — all in one seamless workflow. Features a beautiful Streamlit UI built on top.

---

## 🧠 How It Works

The system runs four specialized AI agents in sequence, each with a distinct role:

```
User Topic
    │
    ▼
[1] Search Agent   →  Finds recent, reliable web information using Tavily
    │
    ▼
[2] Reader Agent   →  Scrapes the most relevant URL for deep content
    │
    ▼
[3] Writer Chain   →  Drafts a structured, professional research report
    │
    ▼
[4] Critic Chain   →  Reviews & scores the report with actionable feedback
    │
    ▼
Final Report + Critique
```

---

## 🗂️ Project Structure

```
Multi-Agent-AI-System/
├── app.py            # Streamlit web UI
├── agents.py         # Agent definitions & LLM chains
├── pipeline.py       # Core pipeline orchestration logic
├── tools.py          # LangChain tools: web_search, web_scrape
├── requirements.txt  # Python dependencies
└── .gitignore
```

### File Descriptions

| File | Description |
|------|-------------|
| `tools.py` | Defines two LangChain tools: `web_search` (Tavily API) and `web_scrape` (BeautifulSoup) |
| `agents.py` | Creates the Search Agent, Reader Agent, Writer Chain, and Critic Chain using `ChatGroq` (Llama 3.3 70B) |
| `pipeline.py` | Orchestrates all four steps sequentially; can be run from the CLI |
| `app.py` | Full-featured Streamlit frontend with live pipeline status, styled results, and report download |

---

## ✨ Features

- **4-Stage Agentic Pipeline** — search → scrape → write → critique
- **Powered by Llama 3.3 70B** via Groq for fast inference
- **Tavily Search Integration** — fetches up-to-date, reliable web results
- **Web Scraping** — extracts deep content from the most relevant URL
- **Structured Reports** — Introduction, Key Findings, Conclusion, Sources
- **Critic Scoring** — the report is scored /10 with specific feedback
- **Streamlit UI** — dark-themed, responsive interface with live status indicators
- **Markdown Download** — download the final report as a `.md` file
- **CLI Support** — run `pipeline.py` directly without the UI

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/AmanShingane/Multi-Agent-AI-System.git
cd Multi-Agent-AI-System
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

- Get a free Groq API key at [console.groq.com](https://console.groq.com)
- Get a free Tavily API key at [tavily.com](https://tavily.com)

### 4. Run the app

**Streamlit UI:**
```bash
streamlit run app.py
```

**Command-line pipeline:**
```bash
python pipeline.py
# Enter a research topic when prompted
```

---

## 📦 Dependencies

```
langchain
langchain-groq
langchain-core
tavily-python
requests
beautifulsoup4
streamlit
python-dotenv
```

---

## 🤖 Agent Details

### Search Agent
Uses the `web_search` tool (powered by Tavily) to find the top 5 recent and reliable results for a given topic. Returns titles, URLs, and content snippets.

### Reader Agent
Takes the search results, picks the most relevant URL, and scrapes it using `BeautifulSoup`. Returns up to 3,000 characters of clean page text, stripping scripts, styles, navs, and footers.

### Writer Chain
A LangChain chain with a carefully engineered prompt that produces a detailed report structured as:
- **Introduction**
- **Key Findings** (minimum 3 well-explained points)
- **Conclusion**
- **Sources** (all URLs found during research)

### Critic Chain
Evaluates the report and returns feedback in a strict format:
```
Score: X/10
Strengths: ...
Areas to Improve: ...
One line verdict: ...
```

---

## 🖥️ UI Preview

The Streamlit app features:
- A dark, minimal aesthetic with an orange accent palette
- A real-time pipeline status panel (Waiting → Running → Done)
- Collapsible raw output sections for Search and Reader agents
- A rendered Markdown report panel with download button
- A critic feedback panel with color-coded styling

---

## 📝 Example Topics

- *"Quantum computing breakthroughs in 2025"*
- *"Latest developments in large language models"*
- *"Climate change policies in Southeast Asia"*
- *"Philosophy of Franz Kafka"*

---

## 🔧 Configuration

The LLM model is set to `llama-3.3-70b-versatile` with `temperature=0` for deterministic, factual outputs. You can change this in `agents.py`:

```python
llm = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)
```

---

## 📄 License

This project is open source. Feel free to fork, modify, and build on top of it.

---

## 👤 Author

**Aman Shingane**  
[GitHub](https://github.com/AmanShingane/Multi-Agent-AI-System)
