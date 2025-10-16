"""FastAPI application entry point"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routes import auth, task

# Create FastAPI application
app = FastAPI(
    title="FastAPI Monolithic Application",
    description="A FastAPI application with JWT authentication and task management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        Simple status message
    """
    return {"status": "OK"}


# Include routers
app.include_router(auth.router)
app.include_router(task.router)


# Root endpoint
@app.get("/", tags=["Root"])
def root():
    """
    Root endpoint with API information.
    
    Returns:
        Welcome message and links
    """
    return {
        "message": "Welcome to FastAPI Monolithic Application",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
