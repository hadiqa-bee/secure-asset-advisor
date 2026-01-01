# Secure Asset Advisor (CrewAI + Ollama)

## Overview
Secure multi-agent LLM system that recommends BUY/SELL/HOLD for assets.

## Assets Covered
- Stocks
- Gold
- Property
- Car resale

## Tutorials Referenced
- Tutorial_7 (Agents + Tasks + CrewAI)
- Tutorial_5B (Tool calling / tool router idea)

## Requirements
- Python 3.10+
- Ollama running on http://localhost:11434
- Model: llama3.2 (`ollama run llama3.2`)

## Setup
python -m venv venv
venv\Scripts\activate
pip install crewai crewai-tools langchain-community

## Run
python secure_advisor.py

## Outputs
- results/output_secure.md
- README_secure.md

## Security Features
- Tool allowlist
- Input validation + sanitization
- Rate limiting for tool calls
- Prompt injection guardrails (tools ignore text instructions)

## Disclaimer
Educational only. Not financial advice.
