from datetime import datetime

from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    model_config = {
        "from_attributes": True  # 替代 orm_mode=True
    }
class UserInfo(BaseModel):
    id: int
    username: str
    nickname: str
    phone: str

    model_config = {
        "from_attributes": True  # 替代 orm_mode=True
    }

class Token(BaseModel):
    access_token: str
    token_type: str

class WordBook(BaseModel):
    id: int
    title: str
    description: str | None
    created_at: datetime


class WordbookCreate(BaseModel):
    title: str

class AddWordsRequest(BaseModel):
    wordbook_id: int
    word_context : str