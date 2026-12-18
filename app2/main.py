from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "application": "App 2",
        "message": "Running in Virtual Environment 2",
        "port": 8001,
    }