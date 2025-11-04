from sqlalchemy import Column, Integer, String, Text, DateTime,ForeignKey
from datetime import datetime
from ..database import Base

class WordbookWords(Base):
    __tablename__ = 'wordbook_word'
    id = Column(Integer, primary_key=True)
    word = Column(String(100), nullable=False)
    word_id = Column(Integer, ForeignKey('words.id'))
    wordbook_id = Column(Integer, ForeignKey('word_books.id'))
