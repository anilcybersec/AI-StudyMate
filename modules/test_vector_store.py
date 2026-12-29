from modules.chunking import create_pdf_chunks
from modules.vector_store import store_chunks, search_chunks


# Sample PDF pages
sample_pages = [
    {
        "page": 1,
        "text": "Artificial Intelligence is a branch of computer science. " * 30
    },
    {
        "page": 2,
        "text": "Machine Learning is a part of Artificial Intelligence. " * 30
    }
]

# Create chunks
chunks = create_pdf_chunks(sample_pages)

# Generate embeddings and store in ChromaDB
store_chunks(chunks)

# Search test
results = search_chunks("What is Artificial Intelligence?")

print("\nSearch Results:")

for i, document in enumerate(results["documents"][0]):
    page = results["metadatas"][0][i]["page"]

    print("\nPage:", page)
    print("Text:", document[:150])
