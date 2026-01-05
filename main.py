"""
Entry point של האפליקציה - FastAPI
"""
from fastapi import FastAPI
from core.config import settings
from api.users import router as users_router

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)

# הכללת routers
app.include_router(users_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to My Python Project API",
        "version": settings.app_version
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
