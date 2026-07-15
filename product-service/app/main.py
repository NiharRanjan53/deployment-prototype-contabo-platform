from datetime import datetime, timezone
import socket

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Product Service")


PRODUCTS = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 75000
    },
    {
        "id": 2,
        "name": "Keyboard",
        "price": 2500
    },
    {
        "id": 3,
        "name": "Mouse",
        "price": 1200
    }
]


@app.get("/")
def home():
    return {
        "service": "Product Service",
        "message": "Welcome to Product Service"
    }


@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "product-service",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/products")
def get_products():
    return {
        "service": "Product Service",
        "host": socket.gethostname(),
        "products": PRODUCTS
    }


@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = next(
        (
            product
            for product in PRODUCTS
            if product["id"] == product_id
        ),
        None
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "service": "Product Service",
        "product": product
    }