from mongo_utils import fetch_all_articles
from embed import embed_text
from chroma_utils import add_documents

from bson import ObjectId

def main():
    print("Fetching articles from MongoDB...")
    articles = fetch_all_articles()
    texts = [a.get("content", "") for a in articles]
    ids = [str(a.get("_id", "")) for a in articles]
    metadatas = [{"title": a.get("title", ""), "_id": str(a.get("_id", ""))} for a in articles]

    print(f"Embedding {len(texts)} articles...")
    embeddings = embed_text(texts)

    print("Storing embeddings in ChromaDB...")
    add_documents(ids, embeddings, metadatas)
    print("Done.")

if __name__ == "__main__":
    main() 