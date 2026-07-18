from app.services.llm_service import generate_answer

answer = generate_answer(
    """
You are a senior software engineer.

Question:

How does dependency injection work in FastAPI?
"""
)

print(answer)
