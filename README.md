# New LangGraph Project

[![CI](https://github.com/langchain-ai/new-langgraph-project/actions/workflows/unit-tests.yml/badge.svg)](https://github.com/langchain-ai/new-langgraph-project/actions/workflows/unit-tests.yml)
[![Integration Tests](https://github.com/langchain-ai/new-langgraph-project/actions/workflows/integration-tests.yml/badge.svg)](https://github.com/langchain-ai/new-langgraph-project/actions/workflows/integration-tests.yml)

# 🧠 Multi-Search AI Research Agent  

An AI-powered research assistant built with **LangGraph** that performs searches across multiple engines (Google, Bing, DuckDuckGo, Brave), analyzes each set of results with tailored prompts, and synthesizes them into one comprehensive, balanced answer.  

---

## 🚀 Features  
- Parallel search across **Google, Bing, DuckDuckGo, and Brave**.  
- Custom **prompt templates** to analyze each engine’s results with a unique lens.  
- Final **synthesis step** that merges perspectives into a single, structured answer.  
- Powered by **LangGraph** for workflow orchestration and **LLMs** for analysis.  
- Extensible to additional search engines or custom APIs.  

---

## 📂 Project Structure  

```
.
├── graph.py          # Orchestration with LangGraph (nodes, edges, workflow)
├── prompts.py        # Prompt templates for analysis & synthesis
├── web_operations.py # Search engine queries via BrightData
└── README.md
```

- **`graph.py`** → Defines the research agent workflow using LangGraph.  
- **`prompts.py`** → Contains system and user prompts for analysis and synthesis.  
- **`web_operations.py`** → Handles search queries using BrightData API.  

---

## 🛠️ Requirements  

- Python 3.10+  
- [LangGraph](https://github.com/langchain-ai/langgraph)  
- [LangChain](https://github.com/langchain-ai/langchain)  
- [pydantic](https://docs.pydantic.dev/)  
- [requests](https://docs.python-requests.org/)  
- [python-dotenv](https://github.com/theskumar/python-dotenv)  

Install dependencies:  
```bash
pip install -r requirements.txt
```  

---

## ⚙️ Environment Setup  

Create a `.env` file in the project root with your API keys:  

```ini
# OpenAI / DeepSeek
OPENAI_API_KEY=your_openai_key
OPENAI_API_BASE=https://api.openai.com/v1
DEEPSEEK_API_KEY=your_deepseek_key
DEEPSEEK_API_BASE=https://api.deepseek.com/v1
DEEPSEEK_MODEL=deepseek-chat

# BrightData (for SERP results)
BRIGHTDATA_API_KEY=your_brightdata_key

# LangSmith (optional for tracing)
LANGSMITH_API_KEY=your_langsmith_key
LANGSMITH_PROJECT=agent
```

---

## ▶️ Usage  

Run the chatbot in your terminal:  

```bash
python graph.py
```

Example session:  

```
Multiple source research agent
Type 'exit' to quit

Ask me anything: What is the difference between LangChain and LangGraph?

Starting parallel research...
Launching Google, Bing, DuckDuckGo, Brave searches...

Final Answer:
LangChain provides tools for building AI workflows, while LangGraph focuses on structured state management, making it easier to build reliable multi-step agents. Together, they can complement each other depending on the use case.
------------------------------------------------------------
```  

---

## 📖 How It Works  

1. **Search Layer (`web_operations.py`)**  
   Queries Google, Bing, DuckDuckGo, and Brave via BrightData.  

2. **Analysis Layer (`prompts.py`)**  
   Custom prompts analyze each search engine’s results differently.  

3. **Orchestration (`graph.py`)**  
   LangGraph defines a workflow:  
   - Parallel searches  
   - Engine-specific analyses  
   - Final synthesis into one response  

---

## 🔮 Future Enhancements  

- Add **source citations** for transparency.  
- Extend with **domain-specific APIs** (finance, healthcare, law).  
- Deploy as a **web app** (Streamlit or FastAPI).  
- Allow **custom weighting** (e.g., prioritize independent sources over mainstream).  

---

## 🤝 Contributing  

Contributions are welcome! Feel free to fork this repository, submit pull requests, or open issues with ideas and improvements.  

---
