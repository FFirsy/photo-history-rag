import math
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    raise RuntimeError("没有找到 DASHSCOPE_API_KEY，请检查 .env 文件")

client = OpenAI(
    api_key=api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

EMBEDDING_MODEL = "text-embedding-v4"
EMBEDDING_DIMENSIONS = 1024
MAX_BATCH_SIZE = 10  # 千问单次请求上限

def embed_texts(texts: list[str]) ->list[list[float]]:
    """把多段文本批量变成向量，自动分批，返回顺序与输入一致。"""
    vectors: list[list[float]] = []

    # range 的第三个参数是步长：0, 10, 20, 30...
    for start in range(0, len(texts), MAX_BATCH_SIZE):
        batch = texts[start : start + MAX_BATCH_SIZE]
        response = client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=batch,
            dimensions=EMBEDDING_DIMENSIONS,
        )
        items = sorted(response.data, key=lambda item: item.index)
        # extend 把这一批的向量逐个追加到总列表
        vectors.extend(item.embedding for item in items)
        print(f"已向量化{len(vectors)}/{len(texts)}条")
    return vectors

def cosine_similarity(a: list[float], b: list[float]) -> float:
    """计算两个向量的余弦相似度，越接近 1 越相似。"""
    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot_product / (norm_a * norm_b)  