#  Agentic IT Helpdesk

A fully autonomous IT Support Agent built with **Phidata**, **Groq (Llama 3)**, and **Vector RAG**.

This agent doesn't just answer questions—it **acts**. It consults internal policy documents to triage issues, interviews users for missing information (like manager approval), and executes SQL commands to create tracking tickets in a local database.

---

##  Features

* ** RAG (Retrieval-Augmented Generation):** connects to a local Knowledge Base (`policy.txt`) to determine if an issue is Tier 1, 2, or 3.
* ** Tool Use (Function Calling):** The agent can write to and read from a local SQLite database to create tickets and check status.
* ** Persistent Memory:** Uses SQLite storage to remember user details (e.g., "My manager is Bruce Wayne") across different sessions.
* ** Smart Routing:** Automatically differentiates between policy questions ("What is the rule for broken screens?") and action requests ("File a ticket").
* ** Interactive UI:** Hosted on a local web server using FastAPI and the Phidata Playground.

---

## 🛠️ Tech Stack

* **Framework:** [Phidata](https://docs.phidata.com) (Agent Orchestration)
* **LLM:** Llama 3.3 70B (via Groq)
* **Vector DB:** ChromaDB (Local embeddings)
* **Database:** SQLite (Ticket system & Chat History)
* **Backend:** FastAPI & Uvicorn

---
