from pydantic import BaseModel
from typing import Generic, TypeVar, Optional, Any
T = TypeVar('T')

class Response(BaseModel,Generic[T]):
    code: int
    msg: str
    data: Optional[T] = None  # 可以是任意类型
    class Config:
        model_config = {
            "from_attributes": True
        }

def response_success(msg,data=None):
    return Response(code=200,msg=msg,data=data)

def response_error(msg,data=None):
    return Response(code=7,msg=msg,data=data)

def response_ok(msg=None,data=None):
    if not msg:
        return Response(code=0,msg="请求成功",data=data)
    return Response(code=0,msg=msg,data=data)
if __name__ == '__main__':
    pass