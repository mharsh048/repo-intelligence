from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.repository import Repository
from app.services.indexing_service import index_repository
from app.models.code_chunk import CodeChunk
from app.schemas.search import SearchRequest
from app.services.search_service import search_repository
from app.api.dependencies import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.repository import (
    RepositoryCreate,
    RepositoryResponse,
)
from app.services.repository_services import clone_repository

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "healthy"}


@router.post(
    "/repositories",
    response_model=RepositoryResponse,
)
def create_repository(
    repository: RepositoryCreate,
    db: Session = Depends(get_db),
):
    return clone_repository(
        repository.github_url,
        db,
    )

@router.post("/repositories/{repository_id}/index")
def index_repo(
    repository_id: str,
    db: Session = Depends(get_db)
):
    repository = db.query(Repository).filter(
        Repository.id == repository_id
    ).first()

    if repository is None:
        return {
            "error": "Repository not found"
        }

    index_repository(repository,db)

    return {
        "message": "Repository indexed successfully"
    }
from app.models.repository import Repository
from app.services.indexing_service import index_repository


@router.post("/repositories/{repository_id}/index")
def index_repo(
    repository_id: str,
    db: Session = Depends(get_db)
):
    repository = db.query(Repository).filter(
        Repository.id == repository_id
    ).first()

    index_repository(repository, db)

    return {"message": "Repository indexed successfully"}

@router.get("/repositories/{repository_id}/symbols")
def get_symbols(
    repository_id: str,
    db: Session = Depends(get_db)
):

    chunks = db.query(CodeChunk).filter(
        CodeChunk.repository_id == repository_id
    ).all()

    return chunks
@router.post("/repositories/{repository_id}/search")
def semantic_search(
    repository_id: str,
    request: SearchRequest,
):
    return search_repository(
        repository_id,
        request.query,
    )
    
@router.post(
    "/repositories/{repository_id}/ask",
    response_model=ChatResponse,
)
def ask_repo(
    repository_id: str,
    request: ChatRequest,
):
    return ask_repository(
        repository_id,
        request.question,
    )
