from fastapi import FastAPI

app = FastAPI()

# Home Route
@app.get("/")
def home():
    return {
        "message": "Welcome to my first FastAPI application!"
    }

# Student Route
@app.get("/student")
def student():
    return {
        "name": "Darren",
        "course": "Python Automation",
        "assignment": "Day 4 FastAPI"
    }