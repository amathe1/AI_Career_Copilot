from rag.embeddings import get_embedding

from rag.chroma_manager import (
    search_chunks
)


def retrieve_docs(
    queries: list[str],
    top_k=3,
    collection_name="resume_chunks"
):

    results_all = []

    for query in queries:

        query_embedding = get_embedding(
            query
        )

        results = search_chunks(
            collection_name=collection_name,
            query_embedding=query_embedding,
            top_k=top_k
        )

        docs = results["documents"][0]

        results_all.extend(
            docs
        )

    return list(
        set(results_all)
    )