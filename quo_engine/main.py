# quo_engine/main.py

from fastapi import FastAPI
from quo_engine.api.routes import router

app = FastAPI()
app.include_router(router)
