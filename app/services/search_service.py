from typing import Any

from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue

from app.core.config import settings
from app.services.embedding_service import get_embedding

client = QdrantClient(url=settings.QDRANT_URL)

COLLECTION_NAME = "code_chunks"

# Number of candidates fetched from Qdrant
INITIAL_RETRIEVAL_COUNT = 20

# Final number of chunks returned to the LLM
FINAL_RESULTS = 6

# Ignore weak matches
MIN_SCORE = 0.35


def _build_filter(repository_id: str) -> Filter:
    """
    Restrict search to a single repository.
    """
    return Filter(
        must=[
            FieldCondition(
                key="repository_id",
                match=MatchValue(value=repository_id),
            )
        ]
    )


def _remove_duplicates(results: list[dict]) -> list[dict]:
    """
    Remove duplicate chunks.

    A chunk is considered duplicate if
    file path + symbol name are identical.
    """

    unique = []
    seen = set()

    for result in results:

        key = (
            result["path"],
            result["symbol_name"],
        )

        if key in seen:
            continue

        seen.add(key)
        unique.append(result)

    return unique


def search_repository(
    repository_id: str,
    query: str,
    top_k: int = FINAL_RESULTS,
) -> list[dict[str, Any]]:
    """
    Semantic search over a repository.

    Steps:
        1. Generate embedding
        2. Query Qdrant
        3. Filter low-score results
        4. Remove duplicates
        5. Return top_k chunks
    """

    query_embedding = get_embedding(query)

    try:

        response = client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_embedding,
            limit=INITIAL_RETRIEVAL_COUNT,
            query_filter=_build_filter(repository_id),
        )

    except Exception as e:
        raise RuntimeError(
            f"Semantic search failed: {e}"
        )

    results = []

    for point in response.points:

        if point.score < MIN_SCORE:
            continue

        payload = point.payload

        results.append(
            {
                "score": round(point.score, 4),
                "path": payload.get("path"),
                "repository_id": payload.get("repository_id"),
                "file_id": payload.get("file_id"),
                "symbol_name": payload.get("symbol_name"),
                "symbol_type": payload.get("symbol_type"),
                "language": payload.get("language"),
                "content": payload.get("content"),
                "start_line": payload.get("start_line"),
                "end_line": payload.get("end_line"),
            }
        )

    results = _remove_duplicates(results)

    results.sort(
        key=lambda x: x["score"],
        reverse=True,
    )

    return results[:top_k]
