
import os
import math
import time

from dotenv import load_dotenv
from rag.embeddings import embed_query
from rag.vector_store import get_all_documents

load_dotenv()

TOP_K = int(os.getenv("TOP_K", "3"))


def cosine_similarity(vector_a, vector_b):

    if len(vector_a) != len(vector_b):
        raise ValueError("Vector dimensions do not match.")

    dot_product = sum(
        a * b
        for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(
        sum(a ** 2 for a in vector_a)
    )

    magnitude_b = math.sqrt(
        sum(b ** 2 for b in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (
        magnitude_a * magnitude_b
    )


def retrieve_documents(query, top_k=TOP_K):

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    documents = get_all_documents()

    if not documents:
        raise ValueError(
            "Knowledge base is empty. Run ingest.py first."
        )

    query_embedding = embed_query(query)

    results = []

    for document in documents:

        similarity = cosine_similarity(
            query_embedding,
            document["embedding"]
        )

        results.append({
            "id": document["id"],
            "source": document["source"],
            "title": document["title"],
            "section": document["section"],
            "content": document["content"],
            "similarity": similarity
        })

    results.sort(
        key=lambda x: x["similarity"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    print("=" * 50)
    print("SEMANTIC RETRIEVAL TEST")
    print("=" * 50)

    query = input("\nEnter your IT support question: ")

    start_time = time.perf_counter()

    results = retrieve_documents(query)

    elapsed_time = time.perf_counter() - start_time

    print(f"\nQuery: {query}")
    print(f"Retrieved Documents: {len(results)}")
    print(f"Retrieval Time: {elapsed_time:.4f}s")

    for rank, document in enumerate(results, start=1):

        print("\n" + "-" * 50)

        print(f"Rank: {rank}")
        print(f"Chunk ID: {document['id']}")
        print(f"Source: {document['source']}")
        print(f"Section: {document['section']}")
        print(f"Similarity: {document['similarity']:.4f}")

        print("\nContent:")
        print(document["content"])
