from fastapi import FastAPI
from .routes import users

app = FastAPI(root_path="/backend-python")

app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
