from dataclasses import dataclass
from pathlib import Path

@dataclass
class Chunk:
    """一个文本块：正文 + 出处信息。"""

    chunk_id: str
    source: str
    title: str
    section: str
    text: str

def split_document(path:Path) -> list[Chunk]:
    """把一篇 Markdown 文档按二级标题切成文本块。"""
    lines = path.read_text(encoding="utf-8").splitlines()

    title = path.stem
    sections: list[tuple[str,list[str]]] = []
    current_section = "导言"
    current_lines: list[str] = []

    for line in lines:
        if line.startswith("# "):
            # 一级标题是摄影师名字
            title = line[2:].strip()
        elif line.startswith("## "):
            # 遇到新章节：先把上一节存起来，再开始新的一节
            if current_lines:
                sections.append((current_section,current_lines))
            current_section = line[3:].strip()
            current_lines = []
        else:
            # 普通正文行，归入当前章节
            current_lines.append(line)

    # 循环结束后，最后一节还没有存，补上
    if current_lines:
        sections.append((current_section,current_lines))

    chunks:list[Chunk] = []
    for index, (section, section_lines) in enumerate(sections,start=1):
        body = "\n".join(section_lines).strip()
        if not body:
            continue
        chunks.append(
            Chunk(
                chunk_id=f"{path.stem}-{index:02d}",
                source=path.name,
                title=title,
                section=section,
                text=f"{title} | {section}\n{body}",
            )
        )
    return chunks


def load_all_chunks(raw_dir:Path)-> list[Chunk]:
    """读取目录下所有 Markdown 文档，返回全部文本块。"""
    chunks:list[Chunk] = []
    for path in sorted(raw_dir.glob("*.md")):
        # extend 是把一个列表的元素逐个加入；append 是把整个列表当一个元素加入
        chunks.extend(split_document(path))
    return chunks

def main()-> None:
    # __file__ 是当前文件路径；parent 是 app 文件夹，再 parent 是项目根目录
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"

    chunks = load_all_chunks(raw_dir)
    print(f"共切出 {len(chunks)} 个文本块\n")

    # 打印前 3 块，检查切分结果是否合理
    for chunk in chunks[:3]:
        preview = chunk.text.replace("\n"," ")[:80]
        print(f"[{chunk.chunk_id}] {chunk.title} / {chunk.section}（{len(chunk.text)} 字）")
        print(f"  {preview}……\n")

if __name__ == "__main__":
    main()