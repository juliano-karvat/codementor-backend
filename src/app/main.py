from fastapi import FastAPI
from src.app.api.api_v1 import api_router
from src.app.db.base import Base
from src.app.db.session import engine

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(api_router)
