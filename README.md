🔐 Secure Asset Advisor
Multi-Agent LLM System using CrewAI & Ollama

This  implements a multi-agent, LLM-based asset advisory system using CrewAI and local inference via Ollama (llama3.2).

The system assists a user in deciding whether to BUY / SELL / HOLD assets across multiple markets by leveraging:

Specialized LLM-powered agents

Tool calling for grounded data

A secure execution pipeline (in the secure version)

The project is designed for educational and research purposes, demonstrating agent orchestration, tool grounding, and LLM security practices.

🎯 Learning Objectives

Design and implement multi-agent LLM systems

Apply tool calling to reduce hallucinations

Compare secure vs non-secure LLM pipelines

Implement security guardrails for LLM applications

Run LLM systems locally without external APIs

🧩 Case Study

A user owns the following assets:

📈 Stocks

🪙 Gold

🏠 Property

🚗 A car (resale market)

Each asset is analyzed by a specialized agent, and a final Portfolio Advisor Agent aggregates insights to produce cautious, explainable recommendations.

🧠 System Architecture
Agents

Stock Agent – analyzes stock trends

Gold Agent – evaluates gold as a hedge

Property Agent – considers real estate liquidity and growth

Car Market Agent – assesses resale value and depreciation

Advisor Agent – combines all findings into a final plan

Tool Calling

Agents rely on tool functions (mocked market data) instead of free-text assumptions, following the Tutorial_5B tool-routing concept.

🔐 Security Design (Secure Version)

The secure implementation (secure_advisor.py) includes:

✅ Tool allowlisting (only approved tools can be called)

✅ Input validation and sanitization

✅ Rate-limited tool usage

✅ Prompt-injection resistance

✅ Offline execution (no external APIs)

✅ Read-only advisory output (no transactions)

This demonstrates how LLMs can be safely used in decision-support systems.

📁 Project Structure
secure-asset-advisor/
│
├── README.md                     # Main documentation
├── README_secure.md              # Secure version details
├── requirements.txt
│
├── Secure_Asset_Advisor.ipynb    # Executed Jupyter notebook
│
├── asset_advisor_crewai.py       # Normal (non-secure) version
├── secure_advisor.py             # Secure version with guardrails
│
├── results/
│   ├── output_normal.md          # Output from normal version
│   └── output_secure.md          # Output from secure version
│
├── .gitignore
└── LICENSE (optional)

⚙️ Requirements

Python 3.10+

Ollama installed and running

Model installed:

ollama pull llama3.2

🚀 Setup
python -m venv venv
venv\Scripts\activate
pip install crewai crewai-tools langchain-community

▶️ How to Run
Normal Version
python asset_advisor_crewai.py

Secure Version
python secure_advisor.py

📄 Outputs

All executions automatically generate Markdown reports:

results/output_normal.md → Output from non-secure system

results/output_secure.md → Output from secure system

These files contain:

User assets

Tool-generated data

BUY / SELL / HOLD recommendations

Risk and uncertainty notes

📚 Tutorials Referenced

Tutorial_7 – Agents, Tasks, and CrewAI orchestration

Tutorial_5B – Tool calling and routing concepts

⚠️ Disclaimer

This project is for educational purposes only.
It does not provide real financial advice and does not execute transactions.

⭐ Summary
This project demonstrates:

Practical multi-agent LLM design

Safe tool grounding

Local LLM inference

Security-aware AI system development

It reflects real-world best practices for building responsible LLM-powered applications.
