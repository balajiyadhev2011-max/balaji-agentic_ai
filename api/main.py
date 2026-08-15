# //API Entry Point//

from fastapi import FastAPI
from api.routes import router
from api.exceptions import global_exception_handler
from api.middleware import logging_middleware
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="Balaji Agentic AI API",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(logging_middleware)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "Agentic AI API Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "Balaji Agentic AI API"
    }

app.add_exception_handler(
    Exception,
    global_exception_handler
)