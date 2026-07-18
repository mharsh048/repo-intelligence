import os
import uuid

from git import Repo
from sqlalchemy.orm import Session

from app.models.repository import Repository

REPOSITORY_DIR = "repositories"

os.makedirs(REPOSITORY_DIR, exist_ok=True)


def clone_repository(
    github_url: str,
    db: Session,
):
    repo_id = str(uuid.uuid4())

    repo_name = github_url.rstrip("/").split("/")[-1]

    local_path = os.path.join(
        REPOSITORY_DIR,
        repo_id,
    )

    Repo.clone_from(
        github_url,
        local_path,
    )

    repository = Repository(
        id=repo_id,
        name=repo_name,
        github_url=github_url,
        local_path=local_path,
        status="cloned",
    )

    db.add(repository)
    db.commit()
    db.refresh(repository)

    return repository
