from pydantic import BaseModel


class ReplyRequest(BaseModel):
    message: str


class ReplyResponse(BaseModel):
    response: str