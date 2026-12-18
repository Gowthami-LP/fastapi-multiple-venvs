from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "application": "App 5",
        "message": "Running in Virtual Environment 5",
        "port": 8004,
    }