
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_DIR = BASE_DIR / "data" / "database"
DATABASE_PATH = DATABASE_DIR / "metadata.db"


def get_connection():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    #Database Connection Initialization Code
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS collections (
                collection_id TEXT PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                slug TEXT NOT NULL UNIQUE,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                document_id TEXT PRIMARY KEY,
                collection_id TEXT NOT NULL,
                filename TEXT NOT NULL,
                storage_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                page_count INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (collection_id)
                    REFERENCES collections(collection_id),

                UNIQUE (collection_id, sha256)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS pages (
                page_id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id TEXT NOT NULL,
                page_number INTEGER NOT NULL,
                text TEXT NOT NULL,
                char_count INTEGER NOT NULL,

                FOREIGN KEY (document_id)
                    REFERENCES documents(document_id)
                    ON DELETE CASCADE,

                UNIQUE (document_id, page_number)
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_documents_collection
            ON documents(collection_id)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_pages_document
            ON pages(document_id)
        """)

    print(f"Metadata database initialized: {DATABASE_PATH}")


if __name__ == "__main__":
    initialize_database()
