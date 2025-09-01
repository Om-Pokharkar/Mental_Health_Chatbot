from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from app.api.chat_routes import router as chat_router
from app.api.analysis_routes import router as analysis_router
from app.api.emergency_routes import router as emergency_router

app = FastAPI(
    title="Mental Health Chatbot API",
    description="BERT-powered mental health chatbot with sentiment analysis and crisis detection",
    version="1.0.0"
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React development server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat_router, prefix="/api/chat", tags=["chat"])
app.include_router(analysis_router, prefix="/api/analysis", tags=["analysis"])
app.include_router(emergency_router, prefix="/api/emergency", tags=["emergency"])

@app.get("/")
async def root():
    return {
        "message": "Mental Health Chatbot API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "mental-health-chatbot"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 