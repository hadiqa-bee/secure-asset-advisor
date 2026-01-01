# =====================================
# Asset Advisor – CrewAI + Ollama (FAST)
# NORMAL VERSION (no security)
# Writes: results/output_normal.md + README_normal.md
# =====================================

import os
from datetime import datetime
from crewai import Agent, Task, Crew, LLM


# ----------------
# LLM (FASTER MODEL)
# ----------------
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

# ----------------
# TOOLS (Mock Data)
# ----------------
def get_stock_price(ticker: str):
    return {"ticker": ticker, "price": 185, "trend": "upward", "risk": "medium"}

def get_gold_price():
    return {"price_per_tola": 210000, "trend": "stable", "risk": "low"}

def get_property_index(area: str):
    return {"area": area, "trend": "slow growth", "risk": "medium"}

def get_car_price(model: str, year: int):
    return {"model": model, "year": year, "resale_price": "32–35 lacs PKR"}


# ----------------
# AGENTS
# ----------------
stock_agent = Agent(
    role="Stock Market Agent",
    goal="Analyze stock trends",
    backstory="Expert in equity markets",
    llm=llm,
    verbose=True
)

gold_agent = Agent(
    role="Gold Market Agent",
    goal="Analyze gold trends",
    backstory="Expert in precious metals",
    llm=llm,
    verbose=True
)

property_agent = Agent(
    role="Property Market Agent",
    goal="Analyze property market briefly",
    backstory="Expert in real estate trends",
    llm=llm,
    verbose=True
)

car_agent = Agent(
    role="Car Market Agent",
    goal="Analyze car resale value",
    backstory="Expert in vehicle resale",
    llm=llm,
    verbose=True
)

advisor_agent = Agent(
    role="Portfolio Advisor Agent",
    goal="Give buy/sell/hold advice",
    backstory="Risk-aware investment advisor",
    llm=llm,
    verbose=True
)


# ----------------
# TOOL DATA
# ----------------
stock_data = get_stock_price("AAPL")
gold_data = get_gold_price()
property_data = get_property_index("Karachi")
car_data = get_car_price("Toyota Corolla", 2018)


# ----------------
# TASKS (SHORT PROMPTS)
# ----------------
stock_task = Task(
    description=f"Using data {stock_data}, summarize stock outlook in 2 bullets.",
    expected_output="2 short bullets",
    agent=stock_agent
)

gold_task = Task(
    description=f"Using data {gold_data}, summarize gold outlook in 2 bullets.",
    expected_output="2 short bullets",
    agent=gold_agent
)

property_task = Task(
    description=f"Using data {property_data}, summarize property market in 2 bullets only.",
    expected_output="2 short bullets",
    agent=property_agent
)

car_task = Task(
    description=f"Using data {car_data}, summarize car resale outlook in 2 bullets.",
    expected_output="2 short bullets",
    agent=car_agent
)

advisor_task = Task(
    description=(
        f"Stock:{stock_data}\n"
        f"Gold:{gold_data}\n"
        f"Property:{property_data}\n"
        f"Car:{car_data}\n\n"
        "For each asset output BUY/SELL/HOLD + one short reason (max 12 words)."
    ),
    expected_output="Concise portfolio advice",
    agent=advisor_agent
)


# ----------------
# CREW
# ----------------
crew = Crew(
    agents=[stock_agent, gold_agent, property_agent, car_agent, advisor_agent],
    tasks=[stock_task, gold_task, property_task, car_task, advisor_task],
    verbose=True
)


# ----------------
# OUTPUT WRITERS
# ----------------
def write_output_normal_md(path: str, result_text: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(path, "w", encoding="utf-8") as f:
        f.write("# Asset Advisor – Normal Output\n\n")
        f.write(f"**Generated:** {now}\n")
        f.write("**Execution:** Local (CrewAI + Ollama llama3.2)\n\n")

        f.write("## Tool Data Used\n")
        f.write(f"- Stock: `{stock_data}`\n")
        f.write(f"- Gold: `{gold_data}`\n")
        f.write(f"- Property: `{property_data}`\n")
        f.write(f"- Car: `{car_data}`\n\n")

        f.write("## Final Advisor Output\n")
        f.write(str(result_text))
        f.write("\n")


def write_readme_normal_md(path: str):
    content = (
        "# Asset Advisor (Normal) – CrewAI + Ollama\n\n"
        "## Overview\n"
        "This is the **normal (non-secure)** version of the Asset Advisor case study.\n"
        "It demonstrates multi-agent LLM reasoning with tool calling using mock data.\n\n"
        "## Assets Covered\n"
        "- Stocks\n- Gold\n- Property\n- Car resale\n\n"
        "## LLM\n"
        "- Ollama model: llama3.2\n"
        "- Base URL: http://localhost:11434\n\n"
        "## Run\n"
        "```bash\n"
        "python asset_advisor_crewai.py\n"
        "```\n\n"
        "## Output\n"
        "- results/output_normal.md\n\n"
        "## Disclaimer\n"
        "Educational use only. Not financial advice.\n"
    )

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# ----------------
# MAIN (ONLY ONE)
# ----------------
if __name__ == "__main__":
    print("\n🚀 Running NORMAL Asset Advisor...\n")
    result = crew.kickoff()

    print("\n================ FINAL OUTPUT ================\n")
    print(result)
    print("\n=============================================\n")

    write_output_normal_md("results/output_normal.md", result)
    write_readme_normal_md("README_normal.md")

    print("✅ Saved: results/output_normal.md and README_normal.md")
