from sqlalchemy.orm import Session

from app.models.file import File
from app.models.code_chunk import CodeChunk
from app.parsers.parser_factory import ParserFactory
from app.services.file_service import discover_files
from app.services.vector_service import store_chunk

def index_repository(repository, db: Session):

    files = discover_files(repository.local_path)

    print(f"Found {len(files)} files")

    for file_data in files:

        parser = ParserFactory.get_parser(
            file_data["language"]
        )

        if parser is None:
            continue

        file = File(
            repository_id=repository.id,
            path=file_data["path"],
            language=file_data["language"],
            size=file_data["size"],
            status="indexed"
        )

        db.add(file)
        db.flush()

        try:

            with open(
                file_data["path"],
                "r",
                encoding="utf-8"
            ) as f:

                code = f.read()

        except Exception:

            continue

        symbols = parser.extract_symbols(code)

        for symbol in symbols:

            chunk = CodeChunk(

                repository_id=repository.id,

                file_id=file.id,

                symbol_name=symbol["name"],

                symbol_type=symbol["type"],

                language=file.language,

                start_line=symbol["start_line"],

                end_line=symbol["end_line"],

                content=symbol["content"]

            )

            db.add(chunk)
            db.flush()
            store_chunk(chunk,file.path)

    db.commit()

    print("Repository indexed.")
