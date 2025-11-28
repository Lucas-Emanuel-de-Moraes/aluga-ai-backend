from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas

router = APIRouter()

@router.post("/", response_model=schemas.Avaliacao)
def create_avaliacao(
    avaliacao: schemas.AvaliacaoCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    return crud.create_avaliacao(db=db, avaliacao=avaliacao, avaliador_id=current_user.id_usuario)

@router.get("/", response_model=List[schemas.Avaliacao])
def read_avaliacoes(
    skip: int = 0,
    limit: int = 100,
    imovel_id: Optional[int] = Query(None),
    usuario_id: Optional[int] = Query(None),
    db: Session = Depends(database.get_db)
):
    return crud.get_avaliacoes(db, skip=skip, limit=limit, imovel_id=imovel_id, usuario_id=usuario_id)

@router.get("/{avaliacao_id}", response_model=schemas.Avaliacao)
def read_avaliacao(avaliacao_id: int, db: Session = Depends(database.get_db)):
    db_avaliacao = crud.get_avaliacao(db, avaliacao_id=avaliacao_id)
    if db_avaliacao is None:
        raise HTTPException(status_code=404, detail="Avaliação não encontrada")
    return db_avaliacao

@router.put("/{avaliacao_id}", response_model=schemas.Avaliacao)
def update_avaliacao(
    avaliacao_id: int,
    avaliacao_update: schemas.AvaliacaoUpdate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_avaliacao = crud.get_avaliacao(db, avaliacao_id=avaliacao_id)
    if db_avaliacao is None:
        raise HTTPException(status_code=404, detail="Avaliação não encontrada")
    
    # Apenas o avaliador pode editar a avaliação
    if db_avaliacao.id_avaliador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.update_avaliacao(db, avaliacao_id=avaliacao_id, avaliacao_update=avaliacao_update)

@router.delete("/{avaliacao_id}")
def delete_avaliacao(
    avaliacao_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_avaliacao = crud.get_avaliacao(db, avaliacao_id=avaliacao_id)
    if db_avaliacao is None:
        raise HTTPException(status_code=404, detail="Avaliação não encontrada")
    
    # Apenas o avaliador pode deletar a avaliação
    if db_avaliacao.id_avaliador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    crud.delete_avaliacao(db, avaliacao_id=avaliacao_id)
    return {"message": "Avaliação deletada com sucesso"}
