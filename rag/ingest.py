from parser.parser_factory import parse_document

from rag.chunker import create_chunks

from rag.embeddings import get_embedding

from rag.chroma_manager import add_chunks


def ingest_document(
    file_path: str,
    collection_name: str
):

    document = parse_document(
        file_path
    )

    chunks = create_chunks(
        document["content"]
    )

    embeddings = [
        get_embedding(chunk)
        for chunk in chunks
    ]

    metadata = [
        {
            "source": document["file_name"],
            "chunk_id": index
        }
        for index, _ in enumerate(chunks)
    ]

    add_chunks(
        collection_name,
        chunks,
        embeddings,
        metadata
    )

    print(
        f"Ingested {len(chunks)} chunks"
    )