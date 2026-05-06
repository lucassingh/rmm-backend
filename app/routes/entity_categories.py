from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.entity import EntityCategory
from app.schemas.entity import EntityCategoryCreate, EntityCategoryResponse
from app.core.security import get_current_active_user
from app.models.user import User

router = APIRouter()


def require_admin(current_user: User = Depends(get_current_active_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Se requiere rol de administrador")
    return current_user


@router.get("/entity-categories/", response_model=List[EntityCategoryResponse])
def list_entity_categories(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    return db.query(EntityCategory).order_by(EntityCategory.id).all()


@router.post("/entity-categories/", response_model=EntityCategoryResponse)
def create_entity_category(
    payload: EntityCategoryCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    category = EntityCategory(name=payload.name.strip())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@router.get("/entity-categories/{category_id}", response_model=EntityCategoryResponse)
def get_entity_category(
    category_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    category = db.query(EntityCategory).filter(EntityCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return category


@router.put("/entity-categories/{category_id}", response_model=EntityCategoryResponse)
def update_entity_category(
    category_id: int,
    payload: EntityCategoryCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    category = db.query(EntityCategory).filter(EntityCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    category.name = payload.name.strip()
    db.commit()
    db.refresh(category)
    return category


@router.delete("/entity-categories/{category_id}")
def delete_entity_category(
    category_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    category = db.query(EntityCategory).filter(EntityCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    db.delete(category)
    db.commit()
    return {"message": "Categoría eliminada exitosamente"}
