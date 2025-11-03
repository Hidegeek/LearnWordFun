from fastapi import (FastAPI,
                     __version__ as fastapi_version)
from starlette.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .routers import user,wordbook
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine

Base.metadata.create_all(bind=engine)
app = FastAPI(
    debug=True,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 只允许你的前端地址访问
    allow_credentials=True,
    allow_methods=["*"],  # POST, GET, OPTIONS 等全部允许
    allow_headers=["*"],  # Content-Type 等头允许
)
my_app = FastAPI(
    debug=True,
)

@app.get("/")
async def root():
    return {"message": f"Hello World fastapi version is {fastapi_version}!"}

@app.get("/favicon.ico")
async def favicon():
    return FileResponse("app/static/myico.ico")
@my_app.get("/hello")
async def hello():
    return {"message": "Hello World api"}

app.include_router(user.router)
app.include_router(wordbook.router)