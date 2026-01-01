# Secure Asset Advisor – CrewAI + Ollama

## Project Overview
This project implements a **multi-agent LLM-based asset advisory system** using
**CrewAI** and **local LLM inference via Ollama (llama3.2)**.

The system helps a user decide whether to **BUY / SELL / HOLD** assets across
multiple markets using **LLM-powered agents** and **tool calling**.

---

## Case Study
A person owns:
- Stocks
- Gold
- Property
- A car

The system evaluates current market signals and produces **actionable yet cautious
recommendations**, supported by tool-generated data.

---

## Tutorials Referenced
- **Tutorial_5B** – Tool calling / tool-router concept
- **Tutorial_7** – Agentic AI (Agents, Tasks, CrewAI workflow)

---

## Implementations

### 1️⃣ Normal Version (Baseline)
**File:** `asset_advisor_crewai.py`

**Purpose:**
- Demonstrates basic multi-agent reasoning
- Uses tool calling with mock market data
- No security guardrails applied

**Output:**
- `results/output_normal.md`
- `README_normal.md`

---

### 2️⃣ Secure Version (Protected)
**File:** `secure_advisor.py`

**Security Enhancements:**
- Tool allowlisting
- Input validation & sanitization
- Rate-limited tool calls
- Prompt injection guardrails
- No real transactions executed

**Output:**
- `results/output_secure.md`
- `README_secure.md`

---

## Agents Used
- Stock Market Agent
- Gold Market Agent
- Property Market Agent
- Car Market Agent
- Portfolio Advisor Agent

Each agent performs a specialized task and contributes to the final recommendation.

---

## Technology Stack
- **Python 3.10+**
- **CrewAI**
- **Ollama (llama3.2)**
- Local execution (no cloud APIs)

---

## How to Run

### Normal Version
```bash
python asset_advisor_crewai.py
