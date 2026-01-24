from fastapi import FastAPI

app = FastAPI(title="Smart Todo App")

@app.get("/")
def home():
    return "Welcome to Smart Todo App"