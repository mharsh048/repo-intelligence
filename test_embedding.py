from app.services.embedding_service import get_embedding

embedding = get_embedding("Hello World")

print(len(embedding))
print("SUCCESS")
