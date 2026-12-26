import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    raise RuntimeError("没有找到 DASHSCOPE_API_KEY，请检查 .env 文件")

client = OpenAI(
    api_key = api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

response = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system","content": "你是一位摄影史助手，回答简洁准确。"},
        {"role": "user", "content": "布列松的“决定性瞬间”是什么意思？"},
    ],
    temperature = 0.2,
)

print(response.choices[0].message.content)
