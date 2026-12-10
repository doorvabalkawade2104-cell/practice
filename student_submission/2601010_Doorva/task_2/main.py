
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

# Database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="doorva2104",
        database="company1"
    )

# Pydantic model
class Input(BaseModel):
    name: str
    email: EmailStr
    course: str

# Insert student details
@app.post("/insert")
def insert(data: Input):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name, str(data.email), data.course)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "message": "Student inserted successfully",
        "name": data.name,
        "email": data.email,
        "course": data.course
    }
