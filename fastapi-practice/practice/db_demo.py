import sqlite3
from fastapi import FastAPI

app = FastAPI()

def run(query, params=()):
    conn = sqlite3.connect("students.db")   # database file kholo
    rows = conn.execute(query, params).fetchall()
    conn.commit()                           # changes save karo
    conn.close()
    return rows

run("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT)")

@app.post("/students", status_code=201)
def add_student(name: str):
    run("INSERT INTO students (name) VALUES (?)", (name,))
    return {"message": "saved"}

@app.get("/students")
def get_students():
    rows = run("SELECT id, name FROM students")
    return [{"id": r[0], "name": r[1]} for r in rows]