# 🌀 Wyrd Wiki RAG Assistant
**AI Engineer - R1: Trial By Fire**

A local-first Retrieval-Augmented Generation (RAG) system built to transform the Wyrd Media Labs Company Wiki into an intelligent, interactive assistant. This project uses **Llama 3** to provide witty, brand-aligned answers based on internal documentation.

## 🚀 Quick Start

### 1. Prerequisites
* **Python 3.10+**
* **Ollama:** [Download & Install Ollama](https://ollama.com/)
* **Models:** Open your terminal and run:
  ```zsh
  ollama pull llama3
  ollama pull nomic-embed-text

## 2. Installation

Clone this folder and install the required Python libraries:
pip install langchain langchain-community langchain-ollama chromadb pymupdf


## 3. Usage

Interactive Wiki Chat (Live CLI):
Run this to talk to the Wiki in real-time through your terminal.

python3 main.py

Support Inbox Solver (Batch Mode):
Run this to automatically generate replies for questions listed in inbox.txt.


python3 solve_inbox.py


## Technical Stack
LLM Engine: Llama 3 (via Ollama)

Embeddings: nomic-embed-text (1024d)

Vector Store: ChromaDB (Local Persistent Storage)

Framework: LangChain (LCEL)

## Key Features
Privacy-First: 100% local inference. No data ever leaves your hardware, ensuring company secrets stay private.

Semantic Retrieval: Unlike keyword search, this system understands the intent behind questions (e.g., asking about "goals" will correctly retrieve the "mission" section).

Wyrd Persona: Custom prompt engineering ensures the AI responds with the "witty, grounded, and audacious" voice of Wyrd Media Labs.

Smart Chunking: Uses a RecursiveCharacterTextSplitter (600/100) to maintain narrative flow across the company's "Acts."

## 📂 Project Structure
main.py: The core RAG logic and interactive chat interface.

solve_inbox.py: Automation script for bulk-answering support queries.

wiki.txt: The curated knowledge base extracted from the Notion Wiki.

Analysis.md: Detailed technical breakdown of engineering decisions.