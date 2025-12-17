from fastapi import APIRouter
from ..internal import user

router = APIRouter()

local_memory_users_db = [
    user.User(id="1", user_name="JohnPython", password="password", first_name="John", last_name="Python"),
]


@router.get("")
async def get_users():
    return local_memory_users_db
