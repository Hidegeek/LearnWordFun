from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, database,crud
from ..utils.response import response_error, response_ok, response_success
from ..schemas import WordBook,AddWordsRequest
from ..utils.response import Response

router = APIRouter(
    prefix="/wordbook",
    tags=["wordbook"]
)

# 列表获取单词书
@router.get("/",response_model=Response[list[WordBook]])
def get_wordbooks(db: Session = Depends(database.get_db)):
    return response_ok(data=crud.wordbook.get_wordbooks(db))

#添加单词书
@router.post("/wordbooks",response_model=Response[WordBook])
async def create_wordbook(wordbook: schemas.WordbookCreate,db: Session = Depends(database.get_db)):
    wb = await crud.wordbook.create_wb(db=db, wordbook_title=wordbook.title)
    return response_ok(data=wb)

#删除单词书
@router.delete("/wordbooks/{wordbook_id}",)
def delete_wordbook(wordbook_id: int, db: Session = Depends(database.get_db)):
    if crud.wordbook.delete_wb(db=db, wb_id=wordbook_id):
        return response_success(msg="删除成功")
    return response_error(msg="删除失败,id不存在")

# 单词书id获取 单词书单词列表
@router.get("/{wordbook_id}",)
def get_wordbook_by_id(wordbook_id: int, db: Session = Depends(database.get_db)):
    pass

#批量添加单词书中的单词

@router.post("/words",response_model=Response)
async def add_words_to_wordbook(add_words:AddWordsRequest, db: Session = Depends(database.get_db)):
    # 解析单词

    word_list = [word.strip(" ") for word in add_words.word_context.split("\n")]
    for word in word_list:
        pass
