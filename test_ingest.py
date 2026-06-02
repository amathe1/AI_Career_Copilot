# test_ingest.py

from rag.ingest import ingest_document


ingest_document(
    "data/resumes/ArunMathe_AI_Platform_Engineer.pdf",
    "resume_collection"
)