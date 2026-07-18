from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from app.core.config import settings
from app.services.embedding_service import get_embedding

client = QdrantClient(url=settings.QDRANT_URL)

COLLECTION_NAME = "code_chunks"


def create_collection():
    collections = client.get_collections().collections

    if any(c.name == COLLECTION_NAME for c in collections):
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=768,
            distance=Distance.COSINE
        )
    )


def store_chunk(chunk, file_path: str):
    text = chunk.content.strip()[:2000]

    if len(text) < 30:
        return

    embedding = get_embedding(text)

    client.upsert(
        collection_name=COLLECTION_NAME,
        wait=False,
        points=[
            PointStruct(
                id=chunk.id,
                vector=embedding,
                payload={
                    "repository_id": chunk.repository_id,
                    "file_id": chunk.file_id,
                    "symbol_name": chunk.symbol_name,
                    "symbol_type": chunk.symbol_type,
                    "language": chunk.language,
                    "path": file_path,
                    "content": text,
                    "start_line": chunk.start_line,
                    "end_line": chunk.end_line,
                },
            )
        ],
    )
