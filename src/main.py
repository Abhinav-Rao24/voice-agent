from fastapi import FastAPI

app = FastAPI(
    title="Modular FastAPI Service",
    description="A modular FastAPI service structure",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {"status": "ok", "message": "Welcome to Modular FastAPI Service"}
