# Docu-Flow-AI 📑

**Enterprise Document Audit System** powered by Local LLMs (Ollama) and Heuristic Analysis.
Designed to automate compliance checks against strict standards (GOST, ISO) securely on-premise.

## 🚀 Key Features
*   **Hybrid Analysis Engine:** Combines rule-based XML parsing (margins, fonts) with LLM semantic understanding.
*   **Local LLM Integration:** Uses **Ollama (Llama 3)** for zero-data-leakage processing.
*   **FastAPI Backend:** Async architecture ready for high-load microservices integration.
*   **Smart Fixer:** Auto-generates corrected document versions (Title pages, Bibliographies).

## 🏗 Architecture
*   **Core:** Python 3.10, FastAPI
*   **Parsing:** `lxml` for deep OOXML inspection
*   **AI:** RAG pipeline via local Ollama instance

## 🛠 Usage
1. Install: `pip install -r requirements.txt`
2. Run Server: `python main.py`
3. Swagger UI: Open `http://localhost:8000/docs`

## 📩 Contact
Developed by **Team Sharova ML**.
Open for Enterprise AI integration contracts.
Contact: [Pm.yulia.sharova@proton.me](mailto:Pm.yulia.sharova@proton.me)