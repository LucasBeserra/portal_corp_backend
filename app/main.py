from fastapi import FastAPI
from app.database.connection import engine
from app.database.base import Base
from app.api.routes import auth, users
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Cria as tabelas
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Portal rodando"}

app.include_router(auth.router, prefix="/auth", tags=["Auth"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # libera geral (dev only)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/users", tags=["Users"])