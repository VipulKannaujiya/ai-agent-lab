# College AI Assistant — Agentic RAG Lab

An interactive terminal-based AI Assistant built with **Google GenAI SDK (`gemini-3.5-flash-lite`)** and **ChromaDB**. It combines **Retrieval-Augmented Generation (RAG)** over college rule documents with **Tool Calling** and **Stateful Chat Memory** to answer student queries accurately.

## Features
- **Agentic RAG:** Automatically decides when to query the vector database (`search_college_rules`) vs. structured student records (`check_attendance`, `check_fees`).
- **Real File Ingestion:** Dynamically loads and indexes rules from `college_rules.txt` into ChromaDB without hardcoding.
- **Stateful Multi-Turn Memory:** Remembers context across follow-up questions in an interactive CLI loop.

## Project Structure
- `final_capstone_agent.py` — Main interactive CLI Agentic RAG application.
- `college_rules.txt` — External knowledge base for college policies (attendance, exam fees, library, hostel, scholarship).
- `college_assistant.py` — Combined multi-tool + ChromaDB RAG prototype.
- `simple_rag.py` — Semantic search implementation using ChromaDB.
- `student_agent.py` — Multi-tool calling & stateful chat practice.
- `rag_test.py` & `rag_agent.py` — Vector embeddings (`gemini-embedding-001`) and cosine similarity experiments.

## Setup & Run

1. **Create and activate virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
