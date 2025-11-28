from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas

router = APIRouter()

@router.post("/", response_model=schemas.Mensagem)
def create_mensagem(
    mensagem: schemas.MensagemCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Verificar se o usuário faz parte do chat
    chat = crud.get_chat(db, chat_id=mensagem.id_chat)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat não encontrado")
    
    if chat.id_locador != current_user.id_usuario and chat.id_locatario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.create_mensagem(db=db, mensagem=mensagem, remetente_id=current_user.id_usuario)

@router.get("/chat/{chat_id}", response_model=List[schemas.Mensagem])
def read_mensagens_chat(
    chat_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Verificar se o usuário faz parte do chat
    chat = crud.get_chat(db, chat_id=chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat não encontrado")
    
    if chat.id_locador != current_user.id_usuario and chat.id_locatario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.get_mensagens_chat(db, chat_id=chat_id, skip=skip, limit=limit)

@router.get("/{mensagem_id}", response_model=schemas.Mensagem)
def read_mensagem(
    mensagem_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_mensagem = crud.get_mensagem(db, mensagem_id=mensagem_id)
    if db_mensagem is None:
        raise HTTPException(status_code=404, detail="Mensagem não encontrada")
    
    # Verificar se o usuário faz parte do chat
    chat = crud.get_chat(db, chat_id=db_mensagem.id_chat)
    if chat.id_locador != current_user.id_usuario and chat.id_locatario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return db_mensagem

@router.put("/{mensagem_id}", response_model=schemas.Mensagem)
def update_mensagem(
    mensagem_id: int,
    mensagem_update: schemas.MensagemUpdate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_mensagem = crud.get_mensagem(db, mensagem_id=mensagem_id)
    if db_mensagem is None:
        raise HTTPException(status_code=404, detail="Mensagem não encontrada")
    
    # Apenas o remetente pode editar a mensagem
    if db_mensagem.id_remetente != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.update_mensagem(db, mensagem_id=mensagem_id, mensagem_update=mensagem_update)

@router.delete("/{mensagem_id}")
def delete_mensagem(
    mensagem_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_mensagem = crud.get_mensagem(db, mensagem_id=mensagem_id)
    if db_mensagem is None:
        raise HTTPException(status_code=404, detail="Mensagem não encontrada")
    
    # Apenas o remetente pode deletar a mensagem
    if db_mensagem.id_remetente != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    crud.delete_mensagem(db, mensagem_id=mensagem_id)
    return {"message": "Mensagem deletada com sucesso"}
