import os
from pathlib import Path

from deepagents import AsyncSubAgent, SubAgent, create_deep_agent
from deepagents.backends import FilesystemBackend
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

# 搜索工具只挂在同步调研子 Agent 上
tavily_search = TavilySearch(max_results=5, search_depth="basic")

# 同步子 Agent：market-researcher（进程内，主 Agent 用 task 工具调用）
market_researcher: SubAgent = {
    "name": "market-researcher",
    "description": "市场调研子 Agent。需要调研竞品的定位、核心卖点、定价、目标用户时调用，返回 3 个直接竞品的结构化对比表。",
    "system_prompt": (ROOT / "subagents/market-researcher/AGENTS.md").read_text(encoding="utf-8"),
    "skills": ["subagents/market-researcher/skills/"],
    "tools": [tavily_search],
}

# 异步子 Agent：content-writer（同 server 内的图，省略 url，走 in-process ASGI 传输）
content_writer: AsyncSubAgent = {
    "name": "content-writer",
    "description": "内容撰写子 Agent（后台异步）。需要写博客、落地页文案、营销文案时调用 start_async_task 启动，返回成稿。",
    "graph_id": "content_writer",
}

graph = create_deep_agent(
    model=os.getenv("MODEL"),
    backend=FilesystemBackend(root_dir=str(ROOT), virtual_mode=True),
    memory=["AGENTS.md"],
    skills=["skills/"],
    subagents=[market_researcher, content_writer],
)
