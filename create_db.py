from app.database import Base, engine
from app.models.news import News
from app.models.entity import EntityCategory, Entity

Base.metadata.create_all(bind=engine)