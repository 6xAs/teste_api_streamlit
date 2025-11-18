from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict

from data import contatos


app = FastAPI(title="Contatos API", version="0.1")

# Configura CORS (ajuste allow_origins conforme necessário)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["meta"])
def read_root():
    return {"message": "API de contatos. Use /contatos para obter a lista."}


@app.get("/contatos", tags=["contatos"])
def get_contatos():
    """Retorna a lista de contatos em JSON."""
    return contatos
