from fastapi import FastAPI
from auth.router import router as auth_router
from users.router import router as users_router
from posts.router import router as posts_router
from comments.router import router as comments_router


def register_routes(app: FastAPI):
    app.include_router(auth_router)
    app.include_router(users_router)
    app.include_router(posts_router)
    app.include_router(comments_router)