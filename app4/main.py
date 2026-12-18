from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "application": "App 4",
        "message": "Running in Virtual Environment 4",
        "port": 8003,
    }