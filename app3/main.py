from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "application": "App 3",
        "message": "Running in Virtual Environment 3",
        "port": 8002,
    }