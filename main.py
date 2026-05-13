from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class VersionResponse(BaseModel):
    version: str

def funcHakimova(x: int, y: int):
    return x * y + x - y

@app.get("/")
def root():
    return {"message": "Hello Gruppa320"}

@app.get("/version")
def version() -> VersionResponse:
    return VersionResponse(version="0.1.320.1")

@app.get("/funcFIO")
def get_funcHakimova(x: int, y: int):
    return {"result": funcHakimova(x, y)}