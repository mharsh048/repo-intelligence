import requests

from app.core.config import settings


def get_embedding(text: str) -> list[float]:
    payload = {
        "model": settings.EMBEDDING_MODEL,
        "prompt": text,
    }

    response = requests.post(
        f"{settings.OLLAMA_URL}/api/embeddings",
        json=payload,
    )

    print("\n========== OLLAMA DEBUG ==========")
    print("Model:", settings.EMBEDDING_MODEL)
    print("Status:", response.status_code)
    print("Response:", response.text)
    print("Prompt type:", type(text))
    print("Prompt length:", len(text) if text else 0)
    print("Prompt preview:", repr(text[:200]) if text else None)
    print("==================================\n")

    if response.status_code != 200:
        raise Exception(response.text)

    return response.json()["embedding"]
