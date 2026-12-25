from pathlib import Path

DATA_DIR = Path("data/raw")

def list_documents():
    docs = []
    for path in sorted(DATA_DIR.glob("*")):
        if path.suffix in (".md", ".txt"):
            docs.append(path)
    return docs

def read_document(path):
    return path.read_text(encoding="utf-8")

def main():
    docs = list_documents()
    if not docs:
        print("data/raw 里还没有文档")
        return

    for path in docs:
        text = read_document(path)
        paragraphs = []
        for p in text.split("\n\n"):
            if p.strip():
                paragraphs.append(p)
            
        print(f"{path.name}：{len(text)} 个字符")
        print(f"段落数: {len(paragraphs)}")
        print(text[:100].replace("\n", " "))
        print("---")

if __name__ == "__main__":
    main()