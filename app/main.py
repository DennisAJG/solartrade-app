from fastapi import FastAPI
from app.modules.auth.router import router as auth_router
from app.modules.marketplace.router import router as offers_router


app = FastAPI(title="SolarTrade API")

app.include_router(auth_router)
app.include_router(offers_router)



@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/ready")
def ready():
    return {"status": "ready"}
