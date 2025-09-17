from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.router import api_router


app = FastAPI(title="DMS – User Management Slice (Layered)")


app.add_middleware(
CORSMiddleware,
allow_origins=[o.strip() for o in settings.CORS_ORIGINS.split(",")],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)


app.include_router(api_router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}