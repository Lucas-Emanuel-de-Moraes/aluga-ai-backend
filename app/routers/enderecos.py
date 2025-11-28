from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, schemas

router = APIRouter()

@router.post("/", response_model=schemas.Endereco)
def create_endereco(endereco: schemas.EnderecoCreate, db: Session = Depends(database.get_db)):
    return crud.create_endereco(db=db, endereco=endereco)

@router.get("/", response_model=List[schemas.Endereco])
def read_enderecos(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    enderecos = crud.get_enderecos(db, skip=skip, limit=limit)
    return enderecos

@router.get("/{endereco_id}", response_model=schemas.Endereco)
def read_endereco(endereco_id: int, db: Session = Depends(database.get_db)):
    db_endereco = crud.get_endereco(db, endereco_id=endereco_id)
    if db_endereco is None:
        raise HTTPException(status_code=404, detail="Endereço não encontrado")
    return db_endereco

@router.put("/{endereco_id}", response_model=schemas.Endereco)
def update_endereco(
    endereco_id: int,
    endereco_update: schemas.EnderecoUpdate,
    db: Session = Depends(database.get_db)
):
    db_endereco = crud.update_endereco(db, endereco_id=endereco_id, endereco_update=endereco_update)
    if db_endereco is None:
        raise HTTPException(status_code=404, detail="Endereço não encontrado")
    return db_endereco

@router.delete("/{endereco_id}")
def delete_endereco(endereco_id: int, db: Session = Depends(database.get_db)):
    db_endereco = crud.delete_endereco(db, endereco_id=endereco_id)
    if db_endereco is None:
        raise HTTPException(status_code=404, detail="Endereço não encontrado")
    return {"message": "Endereço deletado com sucesso"}
