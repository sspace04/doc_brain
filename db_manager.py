# db_manager.py
import sqlite3
import pickle

class DBManager:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self._create_tables()

    def _create_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            filename TEXT,
            content TEXT,
            summary TEXT,
            categories TEXT,
            embedding BLOB
        )""")
        self.conn.commit()

    def insert_document(self, filename, content):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO documents (filename, content) VALUES (?, ?)", (filename, content))
        self.conn.commit()
        return cur.lastrowid

    def save_ai_results(self, doc_id, summary, categories, embedding):
        cur = self.conn.cursor()
        cur.execute("UPDATE documents SET summary=?, categories=?, embedding=? WHERE id=?",
                    (summary, ",".join(categories), pickle.dumps(embedding), doc_id))
        self.conn.commit()

    def get_all_texts(self):
        cur = self.conn.cursor()
        cur.execute("SELECT content FROM documents")
        return [row[0] for row in cur.fetchall()]

    def get_all_docs_with_embeddings(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id, filename, content, summary, categories, embedding FROM documents")
        rows = cur.fetchall()
        docs = []
        for row in rows:
            doc_id, filename, content, summary, categories, embedding_blob = row
            embedding = pickle.loads(embedding_blob) if embedding_blob else None
            docs.append({
                "id": doc_id,
                "filename": filename,
                "content": content,
                "summary": summary,
                "categories": categories,
                "embedding": embedding
            })
        return docs
