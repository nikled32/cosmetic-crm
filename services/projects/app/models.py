from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from .database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    code = Column(String(50), unique=True, nullable=False)
    description = Column(Text, default="")
    status = Column(String(30), default="draft")   # draft | active | archived
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    products = relationship(
        "Product", back_populates="project", cascade="all, delete-orphan"
    )


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    name = Column(String(200), nullable=False)
    category = Column(String(100), default="")     # крем, сыворотка, ...
    description = Column(Text, default="")
    version = Column(String(20), default="v0.1")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="products")