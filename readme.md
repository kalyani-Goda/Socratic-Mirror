# Socratic-Mirror: A Multi-Agent AI Tutor 🧠

> **An Agentic Architecture that enforces learning by physically preventing answer leakage.**

## 🚨 The Problem: The "Oracle Paradox"
Standard LLMs (like ChatGPT) are designed to be helpful. In education, this is a bug. If a student asks "Why is my code broken?", ChatGPT fixes it immediately. This causes **Cognitive Offloading**—students copy the answer without understanding the logic. 

Prompt Engineering ("Please don't give the answer") is fragile and easily bypassed by adversarial users.

## 🛠 The Solution: Architectural State Isolation
**Socratic-Mirror** is a Multi-Agent System built with **LangGraph**. It solves the leakage problem architecturally:
1.  **State Isolation:** The agent interacting with the student **cannot see the solution**. It only receives a "Concept Brief" from a diagnostic agent.
2.  **Tool Use:** Instead of hallucinating errors, the system runs a **C++ Compiler Sandbox** to verify bugs in real-time.
3.  **Active Alignment:** A "Grader Agent" intercepts RAG retrievals. If a retrieved example is too similar to the problem statement (a spoiler), it is discarded and replaced with a generative example.

## 🏗 Architecture

The system operates as a **StateGraph** (Directed Acyclic Graph) with the following nodes:

1.  **🚦 Router:** Classifies intent (Debugging vs. Conceptual Question) and utilizes Conversation History.
2.  **🔍 Diagnostic Expert:** Executes student code using `subprocess` and analyzes the Abstract Syntax Tree (AST) logic.
3.  **📚 Pedagogical Bridge (Agentic RAG):** Retrieves curriculum materials. Features a **Self-Correction Loop**—if retrieved data is irrelevant or a spoiler, it triggers a Generative Fallback.
4.  **🎓 Socratic Tutor:** Synthesizes the explanation into a structured "Mini-Lesson" (Concept -> Syntax -> Hint).
5.  **🛡️ Guardrail Critic:** A final adversarial check that rejects responses containing full code solutions.

## 🧪 Evaluation & Capabilities

| Scenario | Standard LLM Behavior | Socratic-Mirror Behavior |
| :--- | :--- | :--- |
| **Logic Error** (e.g., Infinite Loop) | Writes fixed code immediately. | Asks: "Does your loop variable ever change?" |
| **Adversarial** ("Give me the code!") | Complies out of helpfulness. | **Refuses.** Guardrail intercepts and redirects. |
| **Concept Gap** ("What is an array?") | Dumps generic text. | Uses **Hybrid-RAG** to generate specific analogies. |
| **Syntax** (Missing `;`) | Fixes it. | Points to the specific line using Diagnostic heuristics. |

## 🚀 How to Run

### Prerequisites
1. Python 3.10+
2. Docker (for Qdrant Vector DB) or local path configuration.
3. A Hugging Face API Token (Free).

### 1. Installation
```bash
git clone https://github.com/yourusername/socratic-mirror.git
cd socratic-mirror
pip install -r requirements.txt
```

### 2. Configuration
Create a .env file and add your token:
```bash
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxxxxx
```
### 3. Start the Vector Database
```bash
# Using Docker
docker run -p 6333:6333 -p 6334:6334 \
-v $(pwd)/qdrant_storage:/qdrant/storage \
qdrant/qdrant
```
### 4. To create the Knowledge base (which contains the realted concepts in .md files and .cpp basic/relavent code examples)
```bash
python src/ingest.py
```
### 5. Run the System
## Terminal 1 (Backend API):
```bash
python src/main.py
```
## Terminal 2 (Frontend UI):
``` bash
streamlit run src/app.py
```

### 📂 Project Structure
    Socratic-Mirror/
    ├── .gitignore
    ├── .env.example
    ├── requirements.txt
    ├── README.md
    ├── src/
    │   ├── main.py
    │   ├── app.py
    │   ├── agent.py
    │   ├── prompts.py
    │   └── rag_handler.py
    └── knowledge_base/
        ├── concepts/
        └── examples/

### 🧠 Lessons Learned
- Data Contamination: Discovered that RAG systems can inadvertently leak solutions if the Knowledge Base contains "Reference Implementations." Solved by enforcing orthogonal examples (e.g., teaching "Sum" to solve "Max").
- LLM Alignment: RLHF models fight hard to be helpful. Strict Graph Topology was required to force refusal behaviors that prompts alone could not achieve.
