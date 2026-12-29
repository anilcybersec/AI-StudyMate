
import chromadb
from sentence_transformers import SentenceTransformer


# Load local embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create local ChromaDB storage
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="study_materials"
)


def store_chunks(chunks):
    if not chunks:
        print("No chunks available.")
        return

    ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["text"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    embeddings = model.encode(documents).tolist()

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print("Chunks stored successfully!")
    print("Total chunks:", len(chunks))


def search_chunks(query, top_k=3):
    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    return results
