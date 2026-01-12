from pydantic import BaseModel

class UserChat(BaseModel):
    text: str
    