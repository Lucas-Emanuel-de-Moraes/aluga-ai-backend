from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import (
    usuarios, enderecos, imoveis, imagens_imovel, 
    favoritos, chats, mensagens, avaliacoes, uploads, visitas
)

# Criar tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Aluga Aí API",
    description="API para o sistema de intermediação de locações Aluga Aí",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(usuarios.router, prefix="/api/usuarios", tags=["usuarios"])
app.include_router(enderecos.router, prefix="/api/enderecos", tags=["enderecos"])
app.include_router(imoveis.router, prefix="/api/imoveis", tags=["imoveis"])
app.include_router(imagens_imovel.router, prefix="/api/imagens", tags=["imagens"])
app.include_router(favoritos.router, prefix="/api/favoritos", tags=["favoritos"])
app.include_router(chats.router, prefix="/api/chats", tags=["chats"])
app.include_router(mensagens.router, prefix="/api/mensagens", tags=["mensagens"])
app.include_router(avaliacoes.router, prefix="/api/avaliacoes", tags=["avaliacoes"])
app.include_router(uploads.router)
app.include_router(visitas.router, prefix="/api/visitas", tags=["visitas"])

@app.get("/")
async def root():
    return {"message": "Bem-vindo à API do Aluga Aí"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
