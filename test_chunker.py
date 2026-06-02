# test_chunker.py

from parser.parser_factory import parse_document
from rag.chunker import create_chunks

doc = parse_document(
    "data/resumes/ArunMathe_AI_Platform_Engineer.pdf"
)

chunks = create_chunks(
    doc["content"]
)

print(f"Chunks Created: {len(chunks)}")

print("\nFirst Chunk:\n")

print(chunks[0])