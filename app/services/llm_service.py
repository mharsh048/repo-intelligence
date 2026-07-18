import requests

from app.core.config import settings


def generate_answer(
    prompt: str,
    temperature: float = 0.2,
    max_tokens: int = 1024,
):
    """
    Sends a prompt to Ollama and returns the generated response.
    """

    payload = {
        "model": settings.LLM_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }

    try:
        response = requests.post(
            f"{settings.OLLAMA_URL}/api/generate",
            json=payload,
            timeout=300,
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Ollama request failed: {e}")

    data = response.json()

    return data.get("response", "").strip()
