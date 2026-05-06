from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class EntityCategory(Base):
    __tablename__ = "entity_categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)

    entities = relationship("Entity", back_populates="category", cascade="all, delete-orphan")


class Entity(Base):
    __tablename__ = "entities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    image_url = Column(String(500), nullable=True)
    web_url = Column(String(500), nullable=True)
    facebook_url = Column(String(500), nullable=True)
    whatsapp_url = Column(String(500), nullable=True)
    is_white = Column(Boolean, default=False, nullable=False)
    category_id = Column(Integer, ForeignKey("entity_categories.id", ondelete="CASCADE"), nullable=False)

    category = relationship("EntityCategory", back_populates="entities")
