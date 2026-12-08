
import chromadb

# Initialize ChromaDB
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="product_catalog"
)


# Store product embeddings
def store_embeddings(chunks, embeddings):

    ids = [
        f"product_{i}"
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )

    return True


# Search product embeddings
def search_embeddings(query_embedding, top_k=3):

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results
