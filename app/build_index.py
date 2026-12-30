import json
from dataclasses import asdict
from pathlib import Path

from chunking import load_all_chunks
from embeddings import embed_texts

def main() ->None:
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    index_path = project_root / "data" / "index" / "chunks.json"

    # 第一步：切分全部文档
    chunks =load_all_chunks(raw_dir)
    print(f"共切出{len(chunks)} 个文本块")

    # 第二步：批量向量化（只传正文，元数据留在本地）
    vectors = embed_texts([chunk.text for chunk in chunks])

    # 第三步：校验数量和维度，防止向量与文本错位
    assert len(vectors) == len(chunks), "向量数量与文本块数量不一致"
    assert all(len(v) == 1024 for v in vectors), "存在维度不为 1024 的向量"

    # 第四步：把文本块和向量配对，组装成可保存的记录
    records = []
    for chunk , vector in zip(chunks, vectors):
        record = asdict(chunk)
        record["embedding"] = vector
        records.append(record)

    # 第五步：写入 JSON 文件，目录不存在就先创建
    index_path.parent.mkdir(parents=True, exist_ok=True)
    with index_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)

    print(f"索引已写入 {index_path}，共 {len(records)} 条") 

if __name__ == "__main__":
    main()   

