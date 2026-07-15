from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import socket

app = FastAPI(title="User Service")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "service": "User Service",
        "message": "Welcome to User Service"
    }


@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "user-service",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/users")
def get_users():
    return {
        "service": "User Service",
        "host": socket.gethostname(),
        "users": [
            {
                "id": 1,
                "name": "Nihar"
            },
            {
                "id": 2,
                "name": "Somnath"
            },
            {
                "id": 3,
                "name": "John"
            }
        ]
    }


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "id": user_id,
        "name": f"User {user_id}",
        "service": "User Service"
    }