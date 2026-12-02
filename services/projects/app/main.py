from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, get_db

# Создаем таблицы при старте (для локальной разработки и тестов)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Projects Service")

# Обрати внимание: пути начинаются с /health, а не /api/health!
@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/projects", response_model=list[schemas.ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return crud.list_projects(db)

@app.post("/projects", response_model=schemas.ProjectOut, status_code=201)
def create_project(data: schemas.ProjectCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_project(db, data)
    except Exception as e:
        db.rollback()
        raise HTTPException(400, f"cannot create project: {e}")

@app.get("/projects/{project_id}", response_model=schemas.ProjectDetail)
def get_project(project_id: int, db: Session = Depends(get_db)):
    p = crud.get_project(db, project_id)
    if not p:
        raise HTTPException(404, "Project not found")
    return p

@app.post("/projects/{project_id}/products", response_model=schemas.ProductOut, status_code=201)
def add_product(project_id: int, data: schemas.ProductCreate, db: Session = Depends(get_db)):
    if not crud.get_project(db, project_id):
        raise HTTPException(404, "Project not found")
    return crud.create_product(db, project_id, data)