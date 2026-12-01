from sqlalchemy.orm import Session
from . import models, schemas


def create_project(db: Session, data: schemas.ProjectCreate):
    obj = models.Project(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def list_projects(db: Session):
    return db.query(models.Project).order_by(models.Project.id.desc()).all()


def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()


def create_product(db: Session, project_id: int, data: schemas.ProductCreate):
    obj = models.Product(project_id=project_id, **data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj