from pydantic import BaseModel


class CodeChunkResponse(BaseModel):
    id: str
    symbol_name: str
    symbol_type: str
    language: str
    start_line: int
    end_line: int

    class Config:
        from_attributes = True
