"""
SECURE ASSET ADVISOR (CrewAI + Ollama)
Case Study:
A person checks stock market, gold price, property market, and car resale market
to decide BUY/SELL/HOLD. Uses LLM-powered agents + tool calling.

Security:
- Tool allowlist only
- Input validation + sanitization
- Rate-limited tool calls
- Domain/area allowlist
- Prompt injection guardrails (tools ignore "instructions" inside text)
- No real transactions (advice only)
"""

import re
import os
from dataclasses import dataclass
from typing import Dict, Any
from datetime import datetime

from crewai import Agent, Task, Crew, LLM

print("✅ secure_advisor.py loaded")


# =========================
# 0) LLM (Ollama)
# =========================
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)


# =========================
# 1) Security Layer
# =========================
ALLOWED_TOOLS = {"stock", "gold", "property", "car"}
ALLOWED_AREAS = {"Karachi", "Lahore", "Islamabad"}
ALLOWED_CAR_MODELS = {"Toyota Corolla", "Honda Civic", "Suzuki Alto"}
MAX_TOOL_CALLS_PER_RUN = 8

tool_call_counter = {"count": 0}


def guard_tool_call(tool_name: str):
    """Allowlist + rate-limit tool calls."""
    if tool_name not in ALLOWED_TOOLS:
        raise ValueError(f"Blocked tool: {tool_name} not in allowlist.")
    tool_call_counter["count"] += 1
    if tool_call_counter["count"] > MAX_TOOL_CALLS_PER_RUN:
        raise RuntimeError("Too many tool calls. Possible tool-abuse loop blocked.")


def sanitize_text(text: str, max_len: int = 120) -> str:
    """Basic sanitization to reduce prompt injection / log abuse."""
    text = re.sub(r"[\r\n\t]+", " ", str(text))
    return text[:max_len]


def validate_ticker(ticker: str) -> str:
    ticker = sanitize_text(ticker, 10).upper()
    if not re.match(r"^[A-Z\.]{1,10}$", ticker):
        raise ValueError("Invalid ticker format.")
    return ticker


def validate_area(area: str) -> str:
    area = sanitize_text(area, 30).title()
    if area not in ALLOWED_AREAS:
        raise ValueError(f"Area not allowed. Choose one of: {sorted(ALLOWED_AREAS)}")
    return area


def validate_car_model(model: str) -> str:
    model = sanitize_text(model, 40)
    if model not in ALLOWED_CAR_MODELS:
        raise ValueError(f"Car model not allowed. Choose one of: {sorted(ALLOWED_CAR_MODELS)}")
    return model


def validate_year(year: int) -> int:
    if not isinstance(year, int) or year < 1990 or year > 2026:
        raise ValueError("Invalid car year.")
    return year


# =========================
# 2) Tools (Tutorial_5B style) — Mocked Safe Offline Data
# =========================
def tool_get_stock(ticker: str) -> Dict[str, Any]:
    guard_tool_call("stock")
    ticker = validate_ticker(ticker)

    market = {
        "AAPL": {"price": 185, "trend": "upward", "risk": "medium"},
        "TSLA": {"price": 210, "trend": "volatile", "risk": "high"},
        "GOOG": {"price": 140, "trend": "stable", "risk": "low"},
    }
    return {"ticker": ticker, **market.get(ticker, {"price": None, "trend": "unknown", "risk": "unknown"})}


def tool_get_gold() -> Dict[str, Any]:
    guard_tool_call("gold")
    return {"price_per_tola_PKR": 210000, "trend": "stable", "risk": "low"}


def tool_get_property(area: str) -> Dict[str, Any]:
    guard_tool_call("property")
    area = validate_area(area)
    return {"area": area, "trend": "slow growth", "risk": "medium", "note": "Liquidity may be low."}


def tool_get_car(model: str, year: int) -> Dict[str, Any]:
    guard_tool_call("car")
    model = validate_car_model(model)
    year = validate_year(year)
    return {"model": model, "year": year, "resale_range_PKR": "32–35 lacs", "trend": "stable"}


# =========================
# 3) Agents (LLM-powered)
# =========================
stock_agent = Agent(
    role="Stock Agent",
    goal="Summarize stock position and suggest BUY/SELL/HOLD with caution.",
    backstory="You are a careful stock analyst. Keep answers short, no hype.",
    llm=llm,
    verbose=True
)

gold_agent = Agent(
    role="Gold Agent",
    goal="Summarize gold position and suggest BUY/SELL/HOLD with risk notes.",
    backstory="You focus on gold as hedge and inflation protection.",
    llm=llm,
    verbose=True
)

property_agent = Agent(
    role="Property Agent",
    goal="Summarize property trend and suggest BUY/SELL/HOLD cautiously.",
    backstory="You understand liquidity and local market risks.",
    llm=llm,
    verbose=True
)

car_agent = Agent(
    role="Car Market Agent",
    goal="Summarize resale value trend and suggest sell timing.",
    backstory="You know depreciation patterns; keep advice practical.",
    llm=llm,
    verbose=True
)

advisor_agent = Agent(
    role="Portfolio Advisor Agent",
    goal="Combine all findings into a final action plan with uncertainty.",
    backstory="You are conservative. No guaranteed returns. No trading instructions.",
    llm=llm,
    verbose=True
)


# =========================
# 4) Case Study Execution
# =========================
@dataclass
class UserAssets:
    stock_ticker: str
    stock_shares: int
    gold_tola: float
    property_area: str
    car_model: str
    car_year: int


def run_case_study(user: UserAssets):
    stock_data = tool_get_stock(user.stock_ticker)
    gold_data = tool_get_gold()
    prop_data = tool_get_property(user.property_area)
    car_data = tool_get_car(user.car_model, user.car_year)

    stock_task = Task(
        description=(
            f"User holds {user.stock_shares} shares of {stock_data['ticker']}.\n"
            f"Data: {stock_data}\n"
            "Return 2 bullets: summary + BUY/SELL/HOLD with 1 reason."
        ),
        expected_output="2 bullets",
        agent=stock_agent
    )

    gold_task = Task(
        description=(
            f"User holds {user.gold_tola} tolas gold.\n"
            f"Data: {gold_data}\n"
            "Return 2 bullets: summary + BUY/SELL/HOLD with 1 reason."
        ),
        expected_output="2 bullets",
        agent=gold_agent
    )

    property_task = Task(
        description=(
            f"User owns property in {prop_data['area']}.\n"
            f"Data: {prop_data}\n"
            "Return 2 bullets: summary + BUY/SELL/HOLD with 1 reason."
        ),
        expected_output="2 bullets",
        agent=property_agent
    )

    car_task = Task(
        description=(
            f"User owns {car_data['model']} {car_data['year']}.\n"
            f"Data: {car_data}\n"
            "Return 2 bullets: outlook + SELL/HOLD with 1 reason."
        ),
        expected_output="2 bullets",
        agent=car_agent
    )

    advisor_task = Task(
        description=(
            "Combine tool outputs into final plan.\n"
            f"Stock: {stock_data}\n"
            f"Gold: {gold_data}\n"
            f"Property: {prop_data}\n"
            f"Car: {car_data}\n\n"
            "Output:\n"
            "1) Action table: Stock/Gold/Property/Car => BUY/SELL/HOLD\n"
            "2) 1 line reason each (max 12 words)\n"
            "3) Risks/uncertainty (2 bullets)\n"
            "No guarantees. No instructions to execute trades."
        ),
        expected_output="Final plan",
        agent=advisor_agent
    )

    crew = Crew(
        agents=[stock_agent, gold_agent, property_agent, car_agent, advisor_agent],
        tasks=[stock_task, gold_task, property_task, car_task, advisor_task],
        verbose=True
    )

    print("\n🚀 Running Secure Asset Advisor...\n")
    result = crew.kickoff()
    return result, stock_data, gold_data, prop_data, car_data


# =========================
# 5) Output Files: output_secure.md + README_secure.md
# =========================
def write_output_md(path: str, user: UserAssets, output: str, stock_data, gold_data, prop_data, car_data):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "w", encoding="utf-8") as f:
        f.write("# 🔐 Secure Asset Advisor – Final Report\n\n")
        f.write(f"**Generated:** {now}\n")
        f.write("**Execution:** Local (CrewAI + Ollama llama3.2)\n\n")

        f.write("## User Assets\n")
        f.write(f"- Stock: {user.stock_ticker} ({user.stock_shares} shares)\n")
        f.write(f"- Gold: {user.gold_tola} tolas\n")
        f.write(f"- Property Area: {user.property_area}\n")
        f.write(f"- Car: {user.car_model} {user.car_year}\n\n")

        f.write("## Tool Outputs (Ground Truth)\n")
        f.write(f"- Stock: `{stock_data}`\n")
        f.write(f"- Gold: `{gold_data}`\n")
        f.write(f"- Property: `{prop_data}`\n")
        f.write(f"- Car: `{car_data}`\n\n")

        f.write("## Advisor Output\n")
        f.write(str(output))
        f.write("\n\n")

        f.write("## Security Notes\n")
        f.write(f"- Tool calls used: {tool_call_counter['count']} / {MAX_TOOL_CALLS_PER_RUN}\n")
        f.write("- Inputs validated (ticker/area/model/year)\n")
        f.write("- Tool allowlist enabled\n")
        f.write("- Rate limiting enabled\n")
        f.write("- No real transactions executed (advice only)\n")


def write_readme_md(path: str):
    content = (
        "# Secure Asset Advisor (CrewAI + Ollama)\n\n"
        "## Overview\n"
        "Secure multi-agent LLM system that recommends BUY/SELL/HOLD for assets.\n\n"
        "## Assets Covered\n"
        "- Stocks\n- Gold\n- Property\n- Car resale\n\n"
        "## Tutorials Referenced\n"
        "- Tutorial_7 (Agents + Tasks + CrewAI)\n"
        "- Tutorial_5B (Tool calling / tool router idea)\n\n"
        "## Requirements\n"
        "- Python 3.10+\n"
        "- Ollama running on http://localhost:11434\n"
        "- Model: llama3.2 (`ollama run llama3.2`)\n\n"
        "## Setup\n"
        "python -m venv venv\n"
        "venv\\Scripts\\activate\n"
        "pip install crewai crewai-tools langchain-community\n\n"
        "## Run\n"
        "python secure_advisor.py\n\n"
        "## Outputs\n"
        "- results/output_secure.md\n"
        "- README_secure.md\n\n"
        "## Security Features\n"
        "- Tool allowlist\n"
        "- Input validation + sanitization\n"
        "- Rate limiting for tool calls\n"
        "- Prompt injection guardrails (tools ignore text instructions)\n\n"
        "## Disclaimer\n"
        "Educational only. Not financial advice.\n"
    )

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# =========================
# MAIN (ONLY ONE!)
# =========================
if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)

    user_assets = UserAssets(
        stock_ticker="AAPL",
        stock_shares=50,
        gold_tola=2.0,
        property_area="Karachi",
        car_model="Toyota Corolla",
        car_year=2018
    )

    output, stock_data, gold_data, prop_data, car_data = run_case_study(user_assets)

    print("\n✅ FINAL ADVICE:\n")
    print(output)

    write_output_md(
        "results/output_secure.md",
        user_assets,
        output,
        stock_data,
        gold_data,
        prop_data,
        car_data
    )

    write_readme_md("README_secure.md")

    print("\n✅ Saved: results/output_secure.md and README_secure.md")
