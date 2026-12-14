from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.config import settings
from app.database import Base, engine
from app.routes.auth import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title=settings.app_name,
    description="A REST API demonstrating password hashing and JWT-based authentication.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(auth_router)

@app.get("/", tags=["General"])
def root():
    return {"message": "JWT Authentication Service is running"}

@app.get("/health", tags=["General"])
def health():
    return {"status": "healthy"}
