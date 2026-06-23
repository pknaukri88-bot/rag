from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, examples=["What is the refund policy?"])


class Source(BaseModel):
    source: str
    page: int | None = None
    content_preview: str


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
