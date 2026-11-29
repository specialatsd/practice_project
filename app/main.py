from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"msg" : "홈페이지"}

@app.get("/bye")
def bye():
    return {"msg" : "안녕히가세요"}