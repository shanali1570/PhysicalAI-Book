from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Physical AI & Humanoid Robotics Textbook API",
    description="API for serving textbook content, RAG chatbot, authentication, personalization, and translation.",
    version="0.0.1"
)

# Placeholder for custom exception handler
@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "message": f"An unexpected error occurred: {exc.__class__.__name__}",
            "detail": str(exc),
        },
    )

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "API is healthy"}

# Placeholder for including other routers (e.g., rag, auth, personalization, translation)
from backend.src.api.rag import router as rag_router

app.include_router(rag_router)
# app.include_router(auth_router)
# app.include_router(personalization_router)
# app.include_router(translation_router)
