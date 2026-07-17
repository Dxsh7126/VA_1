from fastapi import FastAPI

app = FastAPI(title="Voice Assistant")

@app.get("/")
async def root():
    return {
        "message": "Voice Assistant Backend Running 🚀"
    }