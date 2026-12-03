from typing import Optional

from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI app!"}


@app.get("/greet")
def greet(name: Optional[str] = None):
    if not name:
        name = "guest"
    return {"message": f"Hello, {name}!"}
