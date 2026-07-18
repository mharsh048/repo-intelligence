from typing import List, Dict, Any
from sqlalchemy.orm import joinedload

from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.code_chunk import CodeChunk


class SymbolSearchService:
    """
    Service responsible for searching functions,
    classes, methods and variables stored in PostgreSQL.
    """

    def __init__(self, db: Session):
        self.db = db

    def search(
        self,
        repository_id: str,
        query: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """
        Search symbols by name.

        Example:
            login
            RepositoryService
            create_access_token
            parse_python_file
        """

        query = query.strip()

        if not query:
            return []

        results = (
            self.db.query(CodeChunk)
	    .options(joinedload(CodeChunk.file))
            .filter(CodeChunk.repository_id == repository_id)
            .filter(
                or_(
                    CodeChunk.symbol_name.ilike(f"%{query}%"),
                    CodeChunk.content.ilike(f"%{query}%"),
                )
            )
            .limit(limit)
            .all()
        )

        return [self._serialize(chunk) for chunk in results]

    def search_exact(
        self,
        repository_id: str,
        symbol_name: str,
    ) -> List[Dict[str, Any]]:
        """
        Exact symbol lookup.

        Faster than fuzzy search.

        Example:
            RepositoryService
        """

        results = (
            self.db.query(CodeChunk)
            .filter(CodeChunk.repository_id == repository_id)
            .filter(CodeChunk.symbol_name == symbol_name)
            .all()
        )

        return [self._serialize(chunk) for chunk in results]

    def search_prefix(
        self,
        repository_id: str,
        prefix: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        """
        Search symbols beginning with a prefix.

        Example:

        create_

        returns

        create_user
        create_token
        create_embedding
        """

        results = (
            self.db.query(CodeChunk)
            .filter(CodeChunk.repository_id == repository_id)
            .filter(CodeChunk.symbol_name.ilike(f"{prefix}%"))
            .limit(limit)
            .all()
        )

        return [self._serialize(chunk) for chunk in results]

    def search_by_type(
        self,
        repository_id: str,
        symbol_type: str,
        limit: int = 20,
    ) -> List[Dict[str, Any]]:
        """
        Search only functions/classes/etc.

        Example:

        symbol_type="class"

        returns every class.
        """

        results = (
            self.db.query(CodeChunk)
            .filter(CodeChunk.repository_id == repository_id)
            .filter(CodeChunk.symbol_type == symbol_type)
            .limit(limit)
            .all()
        )

        return [self._serialize(chunk) for chunk in results]

    def search_file_symbols(
        self,
        repository_id: str,
        file_path: str,
    ) -> List[Dict[str, Any]]:
        """
        Return every symbol inside one file.
        """

        results = (
            self.db.query(CodeChunk)
            .filter(CodeChunk.repository_id == repository_id)
            .filter(CodeChunk.path == file_path)
            .all()
        )

        return [self._serialize(chunk) for chunk in results]

    @staticmethod
    def _serialize(chunk: CodeChunk) -> Dict[str, Any]:
        """
        Convert ORM model into JSON-friendly dictionary.
        """

        return {
            "id": chunk.id,
            "repository_id": chunk.repository_id,
            "file_id": chunk.file_id,
            "path": chunk.file.path if chunk.file else None,
            "language": chunk.language,
            "symbol_name": chunk.symbol_name,
            "symbol_type": chunk.symbol_type,
            "content": chunk.content,
            "start_line": chunk.start_line,
            "end_line": chunk.end_line,
            "created_at": chunk.created_at.isoformat()
            if chunk.created_at
            else None,
        }
