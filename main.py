from fastapi import FastAPI
from app.config.routes import router

app = FastAPI()

app.include_router(router)