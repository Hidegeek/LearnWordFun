from sqlalchemy.orm import Session
from app.auth import hashed_password,verify_password
from app import models
from app import schemas

def get_db_name(db: Session, user_creat):
    return db.query(models.User).filter(models.User.username == user_creat.username).first()

# 创建用户
def create_user(db: Session, user_creat):
    print(user_creat.password)
    new_user = models.User(username=user_creat.username,hashed_password=hashed_password(user_creat.password))
    print(new_user)
    db.add(new_user)
    db.commit()
    return new_user

# 用用户名查用户信息
def get_users(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def login_user(db: Session, user: schemas.UserLogin):
    user_db = get_users(db, user.username)
    return verify_password(user.password, user_db.hashed_password)