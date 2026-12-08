
import time

from rag.document_loader import (
    load_documents,
    chunk_documents
)

from rag.embeddings import embed_documents

from rag.vector_store import (
    store_embeddings,
    get_database_info
)


def main():

    start_time = time.perf_counter()

    print("=" * 50)
    print("AGENTIC HELPDESK INGESTION PIPELINE")
    print("=" * 50)

    # Step 1: Load documents
    print("\n[1/4] Loading documents...")

    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    # Step 2: Chunk documents
    print("\n[2/4] Chunking documents...")

    chunks = chunk_documents(documents)

    print(f"Chunks generated: {len(chunks)}")

    if not chunks:
        raise ValueError("No document chunks found.")

    # Step 3: Generate embeddings
    print("\n[3/4] Generating embeddings...")

    embedded_chunks = embed_documents(chunks)

    print(f"Embeddings generated: {len(embedded_chunks)}")

    dimensions = len(
        embedded_chunks[0]["embedding"]
    )

    print(f"Embedding dimensions: {dimensions}")

    # Step 4: Store embeddings
    print("\n[4/4] Storing embeddings in SQLite...")

    total_stored = store_embeddings(
        embedded_chunks
    )

    assert total_stored == len(chunks), (
        "Stored record count does not match chunk count."
    )

    info = get_database_info()

    elapsed_time = time.perf_counter() - start_time

    print("\n" + "=" * 50)
    print("INGESTION SUMMARY")
    print("=" * 50)

    print(f"Source documents: {len(documents)}")
    print(f"Document chunks: {len(chunks)}")
    print(f"Embedding dimensions: {dimensions}")
    print(f"Stored vectors: {total_stored}")
    print(f"Collection: {info['collection_name']}")
    print(f"Database path: {info['database_path']}")
    print(f"Total processing time: {elapsed_time:.2f}s")

    print("\nIngestion completed successfully.")


if __name__ == "__main__":
    main()
