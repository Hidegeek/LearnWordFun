from sqlalchemy.orm import Session
from app import models
from app import schemas
from app.models import Word,StarWord

def add_word_from_starword(word,db:Session):
    my_word = Word()
    if db.query(StarWord).filter_by(word=word).first() is not None:

