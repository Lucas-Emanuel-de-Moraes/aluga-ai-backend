from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas
from ..models import TipoUsuarioEnum

router = APIRouter()

@router.post("/", response_model=schemas.Chat)
def create_chat(
    chat: schemas.ChatCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Verificar se o usuário é locatário
    if current_user.tipo_usuario != TipoUsuarioEnum.Locatario:
        raise HTTPException(status_code=403, detail="Apenas locatários podem iniciar um chat")
    
    # Verificar se o imóvel existe
    imovel = crud.get_imovel(db, imovel_id=chat.id_imovel)
    if not imovel:
        raise HTTPException(status_code=404, detail="Imóvel não encontrado")
    
    # Verificar se o usuário não está tentando iniciar chat consigo mesmo
    if imovel.id_locador == current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não é possível iniciar um chat com você mesmo")
    
    return crud.create_chat(db=db, chat=chat, locador_id=imovel.id_locador)

@router.get("/", response_model=List[schemas.Chat])
def read_chats(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    return crud.get_chats_usuario(db, usuario_id=current_user.id_usuario, skip=skip, limit=limit)

@router.get("/{chat_id}", response_model=schemas.Chat)
def read_chat(
    chat_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_chat = crud.get_chat(db, chat_id=chat_id)
    if db_chat is None:
        raise HTTPException(status_code=404, detail="Chat não encontrado")
    
    # Verificar se o usuário faz parte do chat
    if db_chat.id_locador != current_user.id_usuario and db_chat.id_locatario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return db_chat

@router.delete("/{chat_id}")
def delete_chat(
    chat_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_chat = crud.get_chat(db, chat_id=chat_id)
    if db_chat is None:
        raise HTTPException(status_code=404, detail="Chat não encontrado")
    
    # Verificar se o usuário faz parte do chat
    if db_chat.id_locador != current_user.id_usuario and db_chat.id_locatario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    crud.delete_chat(db, chat_id=chat_id)
    return {"message": "Chat deletado com sucesso"}
