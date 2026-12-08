
import os
import json
import sqlite3

from pathlib import Path
from contextlib import closing
from dotenv import load_dotenv

load_dotenv()

VECTOR_DB_PATH = os.getenv(
    "VECTOR_DB_PATH",
    "./vector_db/knowledge_base.db"
)

COLLECTION_NAME = "it_knowledge_base"


def get_connection():

    Path(VECTOR_DB_PATH).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(VECTOR_DB_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    with closing(get_connection()) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS document_chunks (
                id TEXT PRIMARY KEY,
                source TEXT NOT NULL,
                title TEXT NOT NULL,
                section TEXT NOT NULL,
                content TEXT NOT NULL,
                embedding TEXT NOT NULL
            )
        """)

        connection.commit()


def store_embeddings(embedded_chunks):

    if not embedded_chunks:
        raise ValueError("No embedded chunks to store.")

    initialize_database()

    records = [
        (
            chunk["id"],
            chunk["source"],
            chunk["title"],
            chunk["section"],
            chunk["content"],
            json.dumps(chunk["embedding"])
        )
        for chunk in embedded_chunks
    ]

    with closing(get_connection()) as connection:

        with connection:

            # Replace the existing knowledge base
            # within a single transaction.
            connection.execute(
                "DELETE FROM document_chunks"
            )

            connection.executemany("""
                INSERT INTO document_chunks (
                    id,
                    source,
                    title,
                    section,
                    content,
                    embedding
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, records)

        total_stored = connection.execute("""
            SELECT COUNT(*)
            FROM document_chunks
        """).fetchone()[0]

    return total_stored


def get_all_documents():

    initialize_database()

    with closing(get_connection()) as connection:

        rows = connection.execute("""
            SELECT *
            FROM document_chunks
        """).fetchall()

    documents = []

    for row in rows:

        document = dict(row)

        document["embedding"] = json.loads(
            document["embedding"]
        )

        documents.append(document)

    return documents


def get_database_info():

    initialize_database()

    with closing(get_connection()) as connection:

        total_documents = connection.execute("""
            SELECT COUNT(*)
            FROM document_chunks
        """).fetchone()[0]

    return {
        "database_path": VECTOR_DB_PATH,
        "collection_name": COLLECTION_NAME,
        "total_documents": total_documents
    }


if __name__ == "__main__":

    info = get_database_info()

    print("=" * 50)
    print("VECTOR DATABASE INFORMATION")
    print("=" * 50)

    for key, value in info.items():
        print(f"{key}: {value}")
