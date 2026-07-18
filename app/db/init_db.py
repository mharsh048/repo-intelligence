from app.db.base import Base
from app.db.database import engine

# Import every model here
from app.models.repository import Repository
from app.models.file import File
from app.models.code_chunk import CodeChunk
Base.metadata.create_all(bind=engine)

print("Database initialized successfully.")
