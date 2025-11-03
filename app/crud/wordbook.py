from sqlalchemy.orm import Session
from app import models
from app import schemas

def get_wordbooks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.WordBook).offset(skip).limit(limit).all()