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

def embed_texts(texts:list[str]) -> list[list[float]]:
    """把多段文本批量变成向量，返回顺序与输入一致。"""
    response = client.embeddings.create(
        model = "text-embedding-v4",
        input = texts,
        dimensions = 1024,
    )
    # response.data 里每条结果带 index，表示它对应输入的第几条
    # 按 index 排序，保证返回顺序和输入顺序一致
    items = sorted(response.data, key=lambda item: item.index)
    return [item.embedding for item in items]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """计算两个向量的余弦相似度，越接近 1 越相似。"""
    # zip 把两个列表对应位置的元素配成一对
    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot_product / (norm_a * norm_b)


def main() -> None:
    texts = [
        "布列松强调在事件发生前预判，等待决定性瞬间出现。",
        "街头摄影师会提前观察场景，等待人物与几何构图重合的那一刻。",
        "今天晚饭想吃牛肉汉堡，再配一杯无糖可乐。",
    ]

    vectors = embed_texts(texts)

    print(f"共得到 {len(vectors)} 个向量，每个向量 {len(vectors[0])} 维")
    print(f"第一个向量的前 5 个数：{vectors[0][:5]}\n")

    sim_close = cosine_similarity(vectors[0], vectors[1])
    sim_far = cosine_similarity(vectors[0], vectors[2])
    print(f"第 1 句与第 2 句的相似度：{sim_close:.4f}")
    print(f"第 1 句与第 3 句的相似度：{sim_far:.4f}")



if __name__ == "__main__":
    main()