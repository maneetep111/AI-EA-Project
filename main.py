from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
def home():
    return {"status": "AI server running"}

@app.post("/signal")
def signal():

    signals = ["BUY","SELL","WAIT"]

    return {"signal": random.choice(signals)}
