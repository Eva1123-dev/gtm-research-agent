import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

PROMPT = (Path(__file__).parent / "AGENTS.md").read_text(encoding="utf-8")

graph = create_agent(
    model=os.getenv("MODEL"),
    system_prompt=PROMPT,
    tools=[],
)
