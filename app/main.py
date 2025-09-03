from fastapi import FastAPI, status
from contextlib import asynccontextmanager
from app.database import sessionmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    if sessionmanager._engine is not None:
        # Close the DB connection
        await sessionmanager.close()


app = FastAPI(
    title="Blog API",
    description="An API for managing blog posts",
    version="0.1.0",
    lifespan=lifespan
)


@app.get("/", status_code=status.HTTP_200_OK)
def root():
    return {
        "message": "Welcome to the Blog API",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy"}
