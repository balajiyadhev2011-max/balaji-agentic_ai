from pydantic import BaseModel


class AgentRequest(BaseModel):
    message: str


class AgentResponse(BaseModel):
    status:str
    message: str
    file_path: str | None = None
