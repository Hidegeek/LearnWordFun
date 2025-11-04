from sqlalchemy.orm import Session
from app import models
from app import schemas
from app.models import WordBook


def get_wordbooks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.WordBook).offset(skip).limit(limit).all()

def create_wb(db: Session, wordbook_title: str, wordbook_description=None):
    wb = models.WordBook(title=wordbook_title, description=wordbook_description)
    db.add(wb)
    db.commit()
    db.refresh(wb)
    return wb

def delete_wb(db: Session, wb_id: int):
    wordbook = db.query(models.WordBook).filter_by(id=wb_id).first()
    if wordbook:
        db.delete(wordbook)
        db.commit()
        return wordbook