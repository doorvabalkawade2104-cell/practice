
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def home():
    return {
        "message": "Health is good"
    }


@app.get("/add")
def addition(a: float, b: float):
    return {
        "operation": "Addition",
        "result": a + b
    }


@app.get("/sub")
def subtraction(a: float, b: float):
    return {
        "operation": "Subtraction",
        "result": a - b
    }


@app.get("/mul")
def multiplication(a: float, b: float):
    return {
        "operation": "Multiplication",
        "result": a * b
    }


@app.get("/div")
def division(a: float, b: float):
    if b == 0:
        return {
            "error": "Division by zero is not allowed"
        }

    return {
        "operation": "Division",
        "result": a / b
    }
