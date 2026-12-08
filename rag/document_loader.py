
import os
import re
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def load_documents():
    knowledge_base_path = Path(
        os.getenv("KNOWLEDGE_BASE_PATH", "./knowledge_base")
    )

    documents = []

    if not knowledge_base_path.is_dir():
        raise FileNotFoundError(
            f"Knowledge base not found: {knowledge_base_path}"
        )

    for file_path in sorted(knowledge_base_path.glob("*.md")):

        content = file_path.read_text(encoding="utf-8")

        if not content.strip():
            continue

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents


def chunk_documents(documents):

    chunks = []

    for document in documents:

        content = document["content"]
        source = document["source"]

        title_match = re.search(
            r"^# (.+)$", content, re.MULTILINE
        )

        title = (
            title_match.group(1).strip()
            if title_match else source
        )

        sections = re.split(
            r"^## ", content, flags=re.MULTILINE
        )

        for index, section in enumerate(sections[1:], start=1):

            section = section.strip()

            if not section:
                continue

            heading, _, body = section.partition("\n")

            heading = heading.strip()
            body = body.strip()

            if not body:
                continue

            chunk = {
                "id": f"{Path(source).stem}_{index}",
                "source": source,
                "title": title,
                "section": heading,
                "content": f"{title}\n{heading}\n\n{body}"
            }

            chunks.append(chunk)

    return chunks


if __name__ == "__main__":

    documents = load_documents()
    chunks = chunk_documents(documents)

    print("=" * 50)
    print("DOCUMENT LOADING AND CHUNKING")
    print("=" * 50)

    print(f"Total Documents: {len(documents)}")
    print(f"Total Chunks: {len(chunks)}")

    for chunk in chunks:

        print("-" * 50)
        print(f"Chunk ID: {chunk['id']}")
        print(f"Source: {chunk['source']}")
        print(f"Title: {chunk['title']}")
        print(f"Section: {chunk['section']}")
        print(f"Characters: {len(chunk['content'])}")
