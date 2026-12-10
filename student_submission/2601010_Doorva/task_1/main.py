
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def home():
    return {"message": "Health is good"}

@app.get("/add")
def addition(a: float, b: float):
    return {"result": a + b}

@app.get("/sub")
def subtraction(a: float, b: float):
    return {"result": a - b}

@app.get("/mul")
def multiplication(a: float, b: float):
    return {"result": a * b}

@app.get("/div")
def division(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": a / b}
