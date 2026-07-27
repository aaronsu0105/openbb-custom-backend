import json
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Initialize the API
app = FastAPI(title="Quantitative Signals Protocol")

# OpenBB Workspace requires CORS to allow the frontend to fetch this data
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://pro.openbb.co"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/my_data")
def get_quantitative_signals():
    """Returns a JSON array of quantitative crypto and options signals."""
    # Data is structured here; can be swapped for a SQLAlchemy PostgreSQL query.
    return [
        {"ticker": "BTC", "asset_class": "Crypto", "current_price": 64500.0, "model_confidence": 0.85},
        {"ticker": "ETH", "asset_class": "Crypto", "current_price": 3420.0, "model_confidence": 0.42},
        {"ticker": "SOL", "asset_class": "Crypto", "current_price": 145.0, "model_confidence": 0.78}
    ]

@app.get("/widgets.json")
def get_widgets():
    """Serves the widget configuration directly as a dictionary."""
    return JSONResponse(content={
      "quantitative_signals_widget": {
        "name": "Live Trading Signals",
        "description": "Real-time quantitative model outputs",
        "category": "Custom Data",
        "type": "table",
        "endpoint": "my_data",
        "gridData": {
          "w": 12,
          "h": 8
        }
      }
    })

@app.get("/")
def read_root():
    """Provides a health check and welcome message at the root URL."""
    return {
        "status": "API Online", 
        "message": "Welcome to the Quantitative Signals Protocol API.",
        "endpoints": ["/my_data", "/widgets.json"]
    }