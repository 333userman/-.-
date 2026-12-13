from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import db

@asynccontextmanager
async def lifespan(app):
    await db.init()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/api/apps")
async def apps():
    return await db.all_apps()

app.mount("/", StaticFiles(directory="web", html=True), name="web")