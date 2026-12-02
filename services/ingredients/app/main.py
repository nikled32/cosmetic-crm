import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import Base, engine, get_db

@asynccontextmanager
async def lifespan(_: FastAPI):
    if os.getenv("AUTO_CREATE_TABLES", "false").lower() == "true":
        Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Ingredients Service", lifespan=lifespan)

@app.get("/health")
def health(): return {"status": "ok"}

# Nginx пришлет сюда GET / (потому что срежет /api/ingredients)
@app.get("/", response_model=list[schemas.IngredientOut])
def list_ingredients(db: Session = Depends(get_db)):
    return crud.get_ingredients(db)

# Nginx пришлет сюда POST /
@app.post("/", response_model=schemas.IngredientOut, status_code=201)
def create_ingredient(data: schemas.IngredientCreate, db: Session = Depends(get_db)):
    return crud.create_ingredient(db, data)

# Этот эндпоинт вызывается изнутри Docker (calc -> ingredients)
@app.post("/by-ids", response_model=list[schemas.IngredientOut])
def get_by_ids(ids: list[int], db: Session = Depends(get_db)):
    if not ids: return []
    return crud.get_ingredients_by_ids(db, ids)