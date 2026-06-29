from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Real Estate Assistant API",
    description="Backend service for AI Real Estate Assistant SaaS",
    version="1.0.0"
)

# Configure CORS to allow communication from the Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "version": "1.0.0",
        "service": "api"
    }

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Real Estate Assistant API. Go to /docs for API documentation."}
