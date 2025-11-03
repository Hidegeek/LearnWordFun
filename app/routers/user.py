from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, database,crud,auth
from ..utils.response import response_error,response_ok

router = APIRouter(
    prefix="/user",
    tags=["user"]
)

# 注册
@router.post("/register")
async def register_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    if crud.get_db_name(db, user):
        return response_error(msg="注册失败，用户名已存在")
    crud.create_user(db, user)
    return response_ok(msg="注册成功")

# 用户信息
@router.get("/")
def get_users(username,db: Session = Depends(database.get_db)):
    return crud.get_users(db,username)

@router.post("/login")
def login_user(user: schemas.UserLogin, db: Session = Depends(database.get_db)):
    if crud.get_db_name(db, user) is None:
        return response_error(msg="登录失败，用户名不存在")
    if not crud.login_user(db,user):
        return response_error(msg="登录失败，用户名或密码错误")
    db_user = crud.get_users(db, user.username)
    token = auth.create_access_token({"sub": db_user.username})
    return response_ok(msg="登录成功",data={"access_token": token, "token_type": "bearer"})
@router.get("/me")
def get_me(current_user = Depends(auth.get_current_user)):
    return {"id": current_user.id, "username": current_user.username}
