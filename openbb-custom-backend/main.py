import json
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI(title="OpenBB Custom Backend")

# Allow OpenBB Workspace to access your local API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://pro.openbb.co"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Your Custom Data Endpoint
@app.get("/my_data")
def get_my_data():
    """Returns live market indicators or algorithmic signals."""
    return [
        {"asset": "BTC", "price": 64500, "signal": "BUY", "momentum": 0.85},
        {"asset": "ETH", "price": 3420, "signal": "HOLD", "momentum": 0.42},
        {"asset": "AAPL", "price": 185, "signal": "SELL", "momentum": -0.15}
    ]

# OpenBB Widget Configuration Endpoint
@app.get("/widgets.json")
def get_widgets():
    """Serves the configuration file to the OpenBB Workspace."""
    return JSONResponse(
        content=json.load((Path(__file__).parent.resolve() / "widgets.json").open())
    )