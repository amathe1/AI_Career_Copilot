import chromadb

from config.settings import settings


client = chromadb.PersistentClient(
    path=settings.CHROMA_DB_PATH
)


def get_collection(collection_name: str):

    return client.get_or_create_collection(
        name=collection_name
    )


import uuid


def add_chunks(
    collection_name: str,
    chunks: list,
    embeddings: list,
    metadata: list
):

    collection = get_collection(
        collection_name
    )

    ids = [
        str(uuid.uuid4())
        for _ in chunks
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadata
    )


def search_chunks(
    collection_name: str,
    query_embedding,
    top_k=3
):

    collection = get_collection(
        collection_name
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results

print("chroma_manager loaded")