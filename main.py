from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Student Marks Manager API is running"}

