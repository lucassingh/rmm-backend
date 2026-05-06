import os
import uuid
import logging
from typing import List, Optional

import httpx
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.entity import Entity, EntityCategory
from app.schemas.entity import EntityResponse, EntityCategoryWithEntities
from app.core.security import get_current_active_user
from app.models.user import User

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

ENTITIES_FOLDER = "entities"


def require_admin(current_user: User = Depends(get_current_active_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Se requiere rol de administrador")
    return current_user


def get_storage_config():
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_SERVICE_ROLE")
    bucket_name = os.getenv("SUPABASE_BUCKET", "newsimages")
    if not supabase_url or not supabase_key:
        raise HTTPException(status_code=500, detail="Configuración de Supabase incompleta")
    return supabase_url, supabase_key, bucket_name


async def upload_image_to_storage(file: UploadFile, supabase_url: str, supabase_key: str, bucket_name: str) -> str:
    allowed_types = ["image/jpeg", "image/png", "image/webp", "image/gif"]
    max_size = 5 * 1024 * 1024

    file_content = await file.read()
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Tipo de imagen no soportado. Formatos: JPEG, PNG, WEBP, GIF")
    if len(file_content) > max_size:
        raise HTTPException(status_code=400, detail="Imagen demasiado grande. Máximo 5MB")

    file_ext = os.path.splitext(file.filename)[1].lower() or f".{file.content_type.split('/')[1]}"
    file_name = f"{uuid.uuid4()}{file_ext}"
    file_path = f"{ENTITIES_FOLDER}/{file_name}"

    upload_url = f"{supabase_url}/storage/v1/object/{bucket_name}/{file_path}"
    headers = {
        "Authorization": f"Bearer {supabase_key}",
        "Content-Type": file.content_type,
        "x-upsert": "true"
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(upload_url, content=file_content, headers=headers)
        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail=f"Error al subir imagen: {response.text}")

    return f"{supabase_url}/storage/v1/object/public/{bucket_name}/{file_path}"


async def delete_image_from_storage(image_url: str, supabase_url: str, supabase_key: str, bucket_name: str):
    try:
        prefix = f"{supabase_url}/storage/v1/object/public/{bucket_name}/"
        if image_url.startswith(prefix):
            file_path = image_url[len(prefix):]
            delete_url = f"{supabase_url}/storage/v1/object/{bucket_name}/{file_path}"
            async with httpx.AsyncClient(timeout=15.0) as client:
                await client.delete(
                    delete_url,
                    headers={"Authorization": f"Bearer {supabase_key}", "apikey": supabase_key}
                )
    except Exception as e:
        logger.error(f"Error eliminando imagen de Storage: {str(e)}")


# ─── Endpoint público ──────────────────────────────────────────────────────────

@router.get("/entities/public/", response_model=List[EntityCategoryWithEntities])
def list_public_entities(db: Session = Depends(get_db)):
    categories = (
        db.query(EntityCategory)
        .options(joinedload(EntityCategory.entities))
        .order_by(EntityCategory.id)
        .all()
    )
    return categories


# ─── CRUD admin ────────────────────────────────────────────────────────────────

@router.get("/entities/", response_model=List[EntityResponse])
def list_entities(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    return db.query(Entity).order_by(Entity.category_id, Entity.id).all()


@router.post("/entities/", response_model=EntityResponse)
async def create_entity(
    name: str = Form(...),
    category_id: int = Form(...),
    web_url: Optional[str] = Form(None),
    facebook_url: Optional[str] = Form(None),
    whatsapp_url: Optional[str] = Form(None),
    is_white: str = Form("false"),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    category = db.query(EntityCategory).filter(EntityCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    image_url = None
    if image and image.filename:
        supabase_url, supabase_key, bucket_name = get_storage_config()
        image_url = await upload_image_to_storage(image, supabase_url, supabase_key, bucket_name)

    entity = Entity(
        name=name.strip(),
        image_url=image_url,
        web_url=web_url.strip() if web_url and web_url.strip() else None,
        facebook_url=facebook_url.strip() if facebook_url and facebook_url.strip() else None,
        whatsapp_url=whatsapp_url.strip() if whatsapp_url and whatsapp_url.strip() else None,
        is_white=is_white.lower() in ("true", "1", "yes"),
        category_id=category_id
    )
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity


@router.get("/entities/{entity_id}", response_model=EntityResponse)
def get_entity(
    entity_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    entity = db.query(Entity).filter(Entity.id == entity_id).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")
    return entity


@router.put("/entities/{entity_id}", response_model=EntityResponse)
async def update_entity(
    entity_id: int,
    name: Optional[str] = Form(None),
    category_id: Optional[int] = Form(None),
    web_url: Optional[str] = Form(None),
    facebook_url: Optional[str] = Form(None),
    whatsapp_url: Optional[str] = Form(None),
    is_white: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    entity = db.query(Entity).filter(Entity.id == entity_id).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")

    if category_id is not None:
        category = db.query(EntityCategory).filter(EntityCategory.id == category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
        entity.category_id = category_id

    if name is not None:
        entity.name = name.strip()
    if web_url is not None:
        entity.web_url = web_url.strip() if web_url.strip() else None
    if facebook_url is not None:
        entity.facebook_url = facebook_url.strip() if facebook_url.strip() else None
    if whatsapp_url is not None:
        entity.whatsapp_url = whatsapp_url.strip() if whatsapp_url.strip() else None
    if is_white is not None:
        entity.is_white = is_white.lower() in ("true", "1", "yes")

    if image and image.filename:
        supabase_url, supabase_key, bucket_name = get_storage_config()
        old_image_url = entity.image_url
        entity.image_url = await upload_image_to_storage(image, supabase_url, supabase_key, bucket_name)
        if old_image_url:
            await delete_image_from_storage(old_image_url, supabase_url, supabase_key, bucket_name)

    db.commit()
    db.refresh(entity)
    return entity


@router.delete("/entities/{entity_id}")
async def delete_entity(
    entity_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)
):
    entity = db.query(Entity).filter(Entity.id == entity_id).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Entidad no encontrada")

    if entity.image_url:
        supabase_url, supabase_key, bucket_name = get_storage_config()
        await delete_image_from_storage(entity.image_url, supabase_url, supabase_key, bucket_name)

    db.delete(entity)
    db.commit()
    return {"message": "Entidad eliminada exitosamente"}
