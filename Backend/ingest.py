from pathlib import Path
from services.vector_store import SportVectorStore

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
SPORTS_FILE = DATA_DIR / "sports.json"


def main():

    print("starting sports knowledge")

    vector_store = SportVectorStore()

    documents = vector_store.load_data(SPORTS_FILE)

    print(f"Loaded {len(documents)} documents")

    vector_store.add_documents(documents)

    print("Successfully added documents to vector store")


if __name__ == "__main__":
    main()