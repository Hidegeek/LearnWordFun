from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, database,crud
from ..utils.response import response_error,response_ok


router = APIRouter(
    prefix="/wordbook",
    tags=["wordbook"]
)

@router.get("/",)
def get_wordbooks(db: Session = Depends(database.get_db)):
    res = {"data":crud.wordbook.get_wordbooks(db)}
    return response_ok(data=res)

@router.get("/{wordbook_id}",)
def get_wordbook_by_id(wordbook_id: int, db: Session = Depends(database.get_db)):
    pass

@router.post("/wordbooks",)
def create_wordbook(db: Session = Depends(database.get_db)):
