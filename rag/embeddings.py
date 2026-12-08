
import os
import ollama
from dotenv import load_dotenv

load_dotenv()

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL", "nomic-embed-text"
)

client = ollama.Client(
    host=os.getenv("api_base", "http://localhost:11434")
)


def generate_embeddings(texts):

    if not texts:
        return []

    response = client.embed(
        model=EMBEDDING_MODEL,
        input=texts
    )

    return response["embeddings"]


def embed_documents(chunks):

    texts = [
        f"search_document: {chunk['content']}"
        for chunk in chunks
    ]

    embeddings = generate_embeddings(texts)

    if len(embeddings) != len(chunks):
        raise ValueError("Embedding count does not match chunk count.")

    return [
        {
            **chunk,
            "embedding": embedding
        }
        for chunk, embedding in zip(chunks, embeddings)
    ]


def embed_query(query):

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    embeddings = generate_embeddings([
        f"search_query: {query}"
    ])

    return embeddings[0]


if __name__ == "__main__":

    import time
    from rag.document_loader import (
        load_documents,
        chunk_documents
    )

    documents = load_documents()
    chunks = chunk_documents(documents)

    start_time = time.perf_counter()

    embedded_chunks = embed_documents(chunks)

    elapsed_time = time.perf_counter() - start_time

    print("=" * 50)
    print("DOCUMENT EMBEDDING GENERATION")
    print("=" * 50)

    print(f"Embedding Model: {EMBEDDING_MODEL}")
    print(f"Total Documents: {len(documents)}")
    print(f"Total Chunks: {len(chunks)}")
    print(f"Generated Embeddings: {len(embedded_chunks)}")
    print(f"Processing Time: {elapsed_time:.2f}s")

    for chunk in embedded_chunks:

        print("-" * 50)
        print(f"Chunk ID: {chunk['id']}")
        print(f"Section: {chunk['section']}")
        print(f"Dimensions: {len(chunk['embedding'])}")

    dimensions = {
        len(chunk["embedding"])
        for chunk in embedded_chunks
    }

    assert len(embedded_chunks) == len(chunks)
    assert dimensions == {768}

    print("\nAll document embeddings validated successfully.")

    query = "My laptop cannot connect to Wi-Fi."

    query_embedding = embed_query(query)

    print("\nQUERY EMBEDDING TEST")
    print(f"Query: {query}")
    print(f"Dimensions: {len(query_embedding)}")
    print(f"First 5 values: {query_embedding[:5]}")
