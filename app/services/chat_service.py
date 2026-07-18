from app.services.search_service import search_repository
from app.services.llm_service import generate_answer
from app.utils.logger import logger

logger.info("Searching repository %s", repository_id)

logger.info("Retrieved %d chunks", len(chunks))

logger.info("Generating LLM response")
MAX_CHARS_PER_CHUNK = 1500


MAX_CONTEXT_LENGTH = 1500


def build_prompt(question: str, chunks: list[dict]) -> str:

    context = []

    for idx, chunk in enumerate(chunks, start=1):

        context.append(
            f"""
============================
Source {idx}

File:
{chunk["path"]}

Function/Class:
{chunk["symbol_name"]}

Type:
{chunk["symbol_type"]}

Lines:
{chunk["start_line"]} - {chunk["end_line"]}

Code:

{chunk["content"][:MAX_CONTEXT_LENGTH]}
"""
        )

    repository_context = "\n".join(context)

    prompt = f"""
You are a Senior Software Engineer.

You are answering questions about an indexed GitHub repository.

Rules:

1. Use ONLY the repository context.

2. Never invent information.

3. Mention filenames whenever relevant.

4. Mention function names.

5. Explain step-by-step.

6. If information isn't available, reply:

"I could not find this information in the indexed repository."

Repository Context:

{repository_context}

Question:

{question}

Answer:
"""

def ask_repository(repository_id: str, question: str) -> dict:
    """
    Complete Repository RAG Pipeline

    User Question
          ↓
    Semantic Search (Qdrant)
          ↓
    Retrieve Top-K Code Chunks
          ↓
    Build Prompt
          ↓
    Ollama LLM
          ↓
    Final Answer + Sources
    """

    chunks = search_repository(
        repository_id=repository_id,
        query=question,
        top_k=6,
    )

    if not chunks:
        return {
            "question": question,
            "answer": "No relevant code was found in the repository.",
            "sources": [],
        }

    prompt = build_prompt(question, chunks)

    answer = generate_answer(prompt)

    sources = []

    for chunk in chunks:

        sources.append(
            {
                "file": chunk["path"],
                "symbol": chunk["symbol_name"],
                "symbol_type": chunk["symbol_type"],
                "start_line": chunk["start_line"],
                "end_line": chunk["end_line"],
                "score": chunk["score"],
            }
        )

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
    }
