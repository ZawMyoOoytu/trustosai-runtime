from fastapi import FastAPI
from app.api.execute import router as execute_router

app = FastAPI(title="TrustOsAi Runtime")

app.include_router(execute_router)

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "TrustOsAi"
    }