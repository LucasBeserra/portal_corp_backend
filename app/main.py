from fastapi import FastAPI
from app.database.connection import engine
from app.database.base import Base

app = FastAPI()

# Cria as tabelas
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Portal rodando"}