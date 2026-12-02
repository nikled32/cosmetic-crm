from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str
    category: str = ""
    description: str = ""
    version: str = "v0.1"


class ProductOut(ProductCreate):
    id: int
    project_id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ProjectCreate(BaseModel):
    name: str
    code: str
    description: str = ""
    status: str = "draft"


class ProjectOut(BaseModel):
    id: int
    name: str
    code: str
    description: str
    status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ProjectDetail(ProjectOut):
    products: list[ProductOut] = Field(default_factory=list)