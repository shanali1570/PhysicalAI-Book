from pydantic import BaseModel

class TextbookContent(BaseModel):
    id: str
    chunk_text: str
    module_name: str
    chapter_title: str
    source_url: str
    week_number: int
    is_technical: bool