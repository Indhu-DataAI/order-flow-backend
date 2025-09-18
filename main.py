# main.py
from fastapi import FastAPI
from app.api import router

app = FastAPI(title="OrderFlow AI API", version="1.0.0", description="API for OrderFlow AI - An AI-powered order booking system.")

app.include_router(router)