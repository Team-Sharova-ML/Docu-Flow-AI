import uvicorn
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.api.endpoints import router as api_router

app = FastAPI(
    title="Docu-Flow-AI",
    description="Automated Document Compliance & Audit System (RAG + Heuristics)",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return RedirectResponse(url="/docs")

if __name__ == "__main__":
    print("🚀 Starting Docu-Flow-AI Server...")
    print("Swagger UI available at: http://127.0.0.1:8000/docs")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)