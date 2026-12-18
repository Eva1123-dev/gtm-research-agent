import os
import sys
import time
from dotenv import load_dotenv
from langgraph_sdk import get_sync_client
load_dotenv()

SERVER_URL = os.getenv("LANGGRAPH_URL", "http://127.0.0.1:2024")
# 支持命令行传产品名/关键词：python main.py "Notion"
PRODUCT = sys.argv[1] if len(sys.argv) > 1 else "Linear"

# 客户端：调用 langgraph dev 上注册的 supervisor 图
client = get_sync_client(url=SERVER_URL)

started = time.perf_counter()
state = client.runs.wait(
    None,  # 每次新建一个 thread
    "supervisor",  # langgraph.json 里注册的 graph 名
    input={"messages": [{"role": "user", "content": f"你要调研的产品是{PRODUCT}。"}]},
)
elapsed = time.perf_counter() - started

# 取最后一条 AI 消息的文本
last = state["messages"][-1]
content = last["content"] if isinstance(last, dict) else last.content
if isinstance(content, list):
    content = "\n".join(
        block.get("text", "") if isinstance(block, dict) else str(block)
        for block in content
    )

report = content


# 保存报告到 outputs/（自动避让重名：已存在则用 -v2、-v3 ...）
os.makedirs("outputs", exist_ok=True)
slug = PRODUCT.lower().replace(" ", "-")
output_path = f"outputs/{slug}-gtm-report.md"
version = 1
while os.path.exists(output_path):
    version += 1
    output_path = f"outputs/{slug}-gtm-report-v{version}.md"

with open(output_path, "w", encoding="utf-8") as f:
    f.write(report)
print(f"\n报告已保存到: {output_path}")
print(f"用时: {elapsed:.1f}s")
