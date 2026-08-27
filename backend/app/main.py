from fastapi import FastAPI
from app.routes import (
    dashboard,
    maintenance,
    blocks,
    auth,
    optimization,
    emergency,
    map
)

app = FastAPI(
    title="RailFlow API",
    version="0.1.0"
)

app.include_router(dashboard.router, prefix="/api")
app.include_router(maintenance.router, prefix="/api")
app.include_router(blocks.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(optimization.router, prefix="/api")
app.include_router(emergency.router, prefix="/api")
app.include_router(map.router, prefix="/api")


@app.get("/")
def root():
    return {
        "message": "RailFlow Backend Running Successfully"
    }