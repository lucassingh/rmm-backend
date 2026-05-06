from pydantic import BaseModel
from typing import Optional, List


class EntityCategoryBase(BaseModel):
    name: str


class EntityCategoryCreate(EntityCategoryBase):
    pass


class EntityCategoryResponse(EntityCategoryBase):
    id: int

    class Config:
        from_attributes = True


class EntityBase(BaseModel):
    name: str
    web_url: Optional[str] = None
    facebook_url: Optional[str] = None
    whatsapp_url: Optional[str] = None
    is_white: bool = False
    category_id: int


class EntityCreate(EntityBase):
    pass


class EntityResponse(EntityBase):
    id: int
    image_url: Optional[str] = None

    class Config:
        from_attributes = True


class EntityCategoryWithEntities(EntityCategoryResponse):
    entities: List[EntityResponse] = []

    class Config:
        from_attributes = True
