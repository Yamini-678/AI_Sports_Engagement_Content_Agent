<div align="center">

# ⚡ StapuBox — Sports Engagement AI Studio

**Turn sports knowledge and real-time events into viral, interactive social media content.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Google Gemini](https://img.shields.io/badge/Gemini_API-2.5_Flash-orange.svg?logo=google&logoColor=white)](https://ai.google.dev/)
[![ChromaDB](https://img.shields.io/badge/Vector_DB-ChromaDB-purple.svg)](https://www.trychroma.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

<p align="center">
  <a href="#-core-architecture">Architecture</a> •
  <a href="#-key-features">Key Features</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-project-structure">Project Structure</a> •
  <a href="#-api-documentation">API Docs</a>
</p>

---

</div>

StapuBox is an **AI-powered sports engagement engine** that transforms deep historical archives and breaking sports news into interactive social formats: **MCQs, True/False challenges, polls, fill-in-the-blanks, and number-driven trivia**.

By grounding generation in **Retrieval-Augmented Generation (RAG)**, StapuBox avoids hallucinated stats and delivers strictly validated, social-ready content.

> **Pipeline:** Retrieve ➔ Fact-Check ➔ Structure ➔ Distribute

---

## 🎯 The Problem & The Solution

| Challenge for Creators | How StapuBox Solves It |
| :--- | :--- |
| **Manual Research & Fact-Checking** | Real-time hybrid search (ChromaDB + Tavily Web Intelligence). |
| **LLM Hallucinations on Stats** | Strict RAG context grounding before passing prompts to Gemini. |
| **Formatting Overhead** | Direct-to-format export tailored for Instagram, X, and web cards. |
| **Unpredictable AI Output** | End-to-end data validation enforced via **Pydantic** schemas. |

---

## 🏗️ Core Architecture

```text
                        ┌─────────────────────────┐
                        │   User Request / Web UI │
                        └────────────┬────────────┘
                                     │
                                     ▼
                        ┌─────────────────────────┐
                        │   Agent Dispatch Layer  │
                        └────────────┬────────────┘
                                     │
                 ┌───────────────────┴───────────────────┐
                 ▼                                       ▼
    ┌─────────────────────────┐             ┌─────────────────────────┐
    │  ChromaDB Vector Store  │             │   Tavily Web Search     │
    │  (Historical Archives)  │             │   (Recent / Live News)  │
    └────────────┬────────────┘             └────────────┬────────────┘
                 │                                       │
                 └───────────────────┬───────────────────┘
                                     │ (Fused Context)
                                     ▼
                        ┌─────────────────────────┐
                        │   Gemini 2.5 Flash LLM  │
                        │ (Structured Extraction) │
                        └────────────┬────────────┘
                                     │
                                     ▼
                        ┌─────────────────────────┐
                        │ Pydantic Parsing Layer  │
                        └────────────┬────────────┘
                                     │
                 ┌───────────────────┴───────────────────┐
                 ▼                                       ▼
    ┌─────────────────────────┐             ┌─────────────────────────┐
    │  Social Media Formatter │             │     Web UI Dashboard    │
    │   (Instagram / Twitter) │             │    Interactive Quiz     │
    └─────────────────────────┘             └─────────────────────────┘



✨ Key Features
 🧠 Hybrid RAG Pipeline: Automatically routes queries between local vector embeddings (all-MiniLM-L6-v2) for historical facts and web retrieval for live matches.

 🤖 Grounded Gemini Generation: Utilizes Google Gemini to synthesize dense match logs into snappy, high-retention trivia.

 🧩 Deterministic JSON Schemas: Leverages Pydantic to guarantee zero schema drift for downstream UI components.

 📱 Social Format Presets: Built-in formatters generate ready-to-publish copy with hooks, emojis, and hashtags.


🧰 Tech Stack

Backend Framework   -  Python 3.10+, FastAPI, Uvicorn, Pydantic
LLM & Reasoning     -  Google Gemini API (gemini-2.5-flash)
Vector Database & Embeddings - ChromaDB, Sentence-Transformers (all-MiniLM-L6-v2)
Live Web Intelligence - Tavily Search API
Frontend            -   HTML , CSS , JS

StapuBox/
├── Backend/
│   ├── data/
│   │   └── sports.json              # Seed knowledge base
│   ├── services/
│   │   ├── agent.py                 # Core routing & orchestration agent
│   │   ├── gemini_service.py        # Gemini API client & prompt wrappers
│   │   ├── instagram_formatter.py   # Social media text generation
│   │   ├── vector_store.py          # ChromaDB interface & embedding logic
│   │   └── web_search.py            # Tavily integration for live data
│   ├── config.py                    # Environment & runtime configurations
│   ├── ingest.py                    # Data ingestion & vectorization script
│   ├── main.py                      # FastAPI application entrypoint
│   └── schemas.py                   # Pydantic models & validation rules
├── chroma_db/                       # Persistent local vector storage
├── frontend/                        # Web dashboard client files
├── .env.example                     # Environment template
├── .gitignore
├── requirements.txt                 # Project dependencies
└── README.md


# Clone the repository
git clone [https://github.com/YOUR_USERNAME/StapuBox.git](https://github.com/YOUR_USERNAME/StapuBox.git)
cd StapuBox

# Create and activate virtual environment
# Windows:
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux:
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Add your API keys to .env
# GEMINI_API_KEY=your_gemini_key_here
# TAVILY_API_KEY=your_tavily_key_here

# Launch the Server
uvicorn Backend.main:app --reload