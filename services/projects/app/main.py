import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, get_db

@asynccontextmanager
async def lifespan(_: FastAPI):
    # Автосоздание схемы включается только явно (например, в docker-compose).
    # Тесты управляют своей тестовой БД через dependency override.
    if os.getenv("AUTO_CREATE_TABLES", "false").lower() == "true":
        models.Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Projects Service", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


# ==========================================
# ВНИМАНИЕ: Пути начинаются с "/", так как Gateway
# отрезает /api/projects перед тем, как отправить сюда.
# ==========================================

@app.get("/", response_model=list[schemas.ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return crud.list_projects(db)


@app.post("/", response_model=schemas.ProjectOut, status_code=status.HTTP_201_CREATED)
def create_project(data: schemas.ProjectCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_project(db, data)
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"cannot create project: {e}"
        )


@app.get("/{project_id}", response_model=schemas.ProjectDetail)
def get_project(project_id: int, db: Session = Depends(get_db)):
    p = crud.get_project(db, project_id)
    if not p:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return p


@app.post("/{project_id}/products", response_model=schemas.ProductOut, status_code=status.HTTP_201_CREATED)
def add_product(project_id: int, data: schemas.ProductCreate, db: Session = Depends(get_db)):
    if not crud.get_project(db, project_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return crud.create_product(db, project_id, data)