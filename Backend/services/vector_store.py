import json
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


class SportVectorStore:

    def __init__(
        self,
        collection_name="sports_facts",
        db_path=None,
    ):

        # Project root:
        # StapuBox/
        PROJECT_ROOT = Path(__file__).resolve().parents[2]

        # Always use the same database
        if db_path is None:
            db_path = PROJECT_ROOT / "chroma_db"

        self.db_path = str(db_path)

        self.client = chromadb.PersistentClient(
            path=self.db_path
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name
        )

        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def load_data(self, file_path):

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def add_documents(self, documents):

        if not documents:
            return

        ids = []
        texts = []
        metadatas = []

        for document in documents:

            ids.append(document["id"])

            texts.append(
                document["fact"]
            )

            metadatas.append({
                "sport": document["sport"],
                "topic": document["topic"],
                "source": document["source"],
            })

        embeddings = (
            self.embedding_model
            .encode(texts)
            .tolist()
        )

        self.collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
        )

        print(
            f"Added {len(documents)} documents"
        )

    def search(
        self,
        query,
        sport=None,
        top_k=3,
    ):

        query_embedding = (
            self.embedding_model
            .encode([query])
            .tolist()
        )

        where = None

        if sport:

            where = {
                "sport": sport
            }

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k,
            where=where,
        )

        return results