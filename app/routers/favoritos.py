from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas
from ..models import TipoUsuarioEnum

router = APIRouter()

@router.post("/", response_model=schemas.Favorito)
def create_favorito(
    favorito: schemas.FavoritoCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Agora a comparação funciona porque ambos usam o mesmo enum
    if current_user.tipo_usuario != TipoUsuarioEnum.Locatario:
        raise HTTPException(status_code=403, detail="Apenas locatários podem favoritar imóveis")
    
    return crud.create_favorito(db=db, favorito=favorito, locatario_id=current_user.id_usuario)

@router.get("/", response_model=List[schemas.Favorito])
def read_favoritos(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    return crud.get_favoritos_usuario(db, locatario_id=current_user.id_usuario, skip=skip, limit=limit)

@router.delete("/{favorito_id}")
def delete_favorito(
    favorito_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_favorito = crud.get_favorito(db, favorito_id=favorito_id)
    if db_favorito is None:
        raise HTTPException(status_code=404, detail="Favorito não encontrado")
    
    if db_favorito.id_locatario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    crud.delete_favorito(db, favorito_id=favorito_id)
    return {"message": "Favorito removido com sucesso"}
