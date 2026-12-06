from pathlib import Path

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

from agents import run_support_workflow


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Ecommerce Support Agent API")


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def home():
    return {
        "message": "Ecommerce Support Agent API is running."
    }


@app.post("/chat")
async def chat_endpoint(request: QueryRequest):
    reply = await run_support_workflow(request.query)
    return {"response": reply}


@app.get("/products")
def get_products():
    products_file = BASE_DIR / "products.xlsx"
    return pd.read_excel(products_file).to_dict(orient="records")


@app.get("/cart")
def get_cart():
    cart_file = BASE_DIR / "cart.xlsx"
    return pd.read_excel(cart_file).to_dict(orient="records")
