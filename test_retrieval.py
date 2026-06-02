# test_retrieval.py

from rag.embeddings import get_embedding
from rag.chroma_manager import search_chunks


query = """
What experience does Arun have
with Agentic AI?
"""

query_embedding = get_embedding(query)

results = search_chunks(
    "resume_collection",
    query_embedding,
    top_k=3
)

print("=" * 80)

for i, doc in enumerate(results["documents"][0], start=1):

    print(f"\nChunk {i}")
    print("-" * 40)

    print(doc[:500])