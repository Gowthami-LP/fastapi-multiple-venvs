from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "application": "App 1",
        "message": "Running in Virtual Environment 1",
        "port": 8000,
    }