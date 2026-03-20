"""
main.py
=======
Main FastAPI application entry point. Initializes the app, configures middleware (CORS),
sets up the database, and includes routing for orders.
"""

from fastapi import FastAPI
from routes import orders
from fastapi.middleware.cors import CORSMiddleware
from database import engine
from models import order

# Create database tables if they don't exist
order.Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI()

# Add CORS middleware to allow cross-origin requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow requests from any origin
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Include the orders router with all order-related endpoints
app.include_router(orders.router)


