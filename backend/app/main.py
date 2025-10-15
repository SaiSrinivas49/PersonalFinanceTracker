from fastapi import FastAPI
from . import models
from .database import engine
from .routers import users, expenses
from fastapi.middleware.cors import CORSMiddleware

# Create all database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost:3000", # The address of your React frontend
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(expenses.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Personal Finance Tracker API"}