from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

#uvicorn main:app --reload => this is used to start FastAPI apps


from fastapi import FastAPI

app = FastAPI()


@app.post("/greet")
def greet_user(name: str):
    return {"message": "Hello, " + name + "!"}