from fastapi import FastAPI
from app.core.db import Base, engine

# from app.features.items.models import Item
from app.features.items.router import router as items_router
from app.features.song.router import router as song_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Vertical Slice (Repo + Service)")

@app.get("/")
def msg():
    return ("Hi")

app.include_router(items_router)
app.include_router(song_router)
