from pydantic import BaseModel

class Response(BaseModel):
    code: int
    msg: str
    data: dict | None=None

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