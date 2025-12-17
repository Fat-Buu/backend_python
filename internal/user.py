from pydantic import BaseModel


class User(BaseModel):
    id: str
    user_name: str
    password: str
    first_name: str
    last_name: str
