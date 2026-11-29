from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"msg" : "홈페이지"}

@app.get("/hello")
def hello():
    return {"msg" : "안녕하세요"}