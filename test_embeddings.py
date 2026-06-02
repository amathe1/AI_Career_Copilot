# test_embeddings.py

from rag.embeddings import get_embedding


embedding = get_embedding(
    "Python AWS Terraform Kubernetes"
)

print(type(embedding))

print(len(embedding))