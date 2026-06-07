# Rule-Based AI Chatbot (Logic Engine v1.0)

## 📌 Project Overview
This project is the first milestone of an Industrial Training Kit (Batch 2026). It demonstrates the fundamentals of **Rule-Based AI**, where intelligence is defined by a curated knowledge base and a multi-tier search logic rather than statistical learning.

## ⚙️ Tech Stack
* **Language:** Python 3.11
* **Architecture:** IPO Model (Input-Process-Output)
* **Logic:** Two-Tier Hash Map Lookup & Substring Keyword Scanner

## 🏗️ Architecture (IPO Framework)
1. **Input:** Captures raw user strings and applies **Sanitization** (lowercasing and whitespace stripping) to ensure consistency.
2. **Process:** * **Tier 1 (Exact Match):** Uses a Python Dictionary (Hash Map) for O(1) constant-time lookup for specific queries.
    * **Tier 2 (Keyword Scan):** If Tier 1 fails, the engine scans the input for specific keywords to provide a contextual response.
3. **Output:** Delivers a structured response or a "fallback" message if the query is outside the knowledge base.

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/louayakermi2816-gif/Rule-Based-AI-Chatbot-Logic-Engine-v1.0-.git
   cd Rule-Based-AI-Chatbot-Logic-Engine-v1.0-
   ```
2. (Optional) Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate       # Windows
   # source .venv/bin/activate  # macOS/Linux
   ```
3. Run the script (no external dependencies required):
   ```bash
   python main.py
   ```