from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas

router = APIRouter()

@router.post("/", response_model=schemas.Imovel)
def create_imovel(
    imovel: schemas.ImovelCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Comparar como string
    if current_user.tipo_usuario.value != "Locador":
        raise HTTPException(status_code=403, detail="Apenas locadores podem cadastrar imóveis")
    
    return crud.create_imovel(db=db, imovel=imovel, locador_id=current_user.id_usuario)


@router.get("/", response_model=List[schemas.Imovel])
def read_imoveis(
    skip: int = 0,
    limit: int = 100,
    locador_id: Optional[int] = Query(None),
    db: Session = Depends(database.get_db)
):
    imoveis = crud.get_imoveis(db, skip=skip, limit=limit, locador_id=locador_id)
    return imoveis

@router.get("/{imovel_id}", response_model=schemas.Imovel)
def read_imovel(imovel_id: int, db: Session = Depends(database.get_db)):
    db_imovel = crud.get_imovel(db, imovel_id=imovel_id)
    if db_imovel is None:
        raise HTTPException(status_code=404, detail="Imóvel não encontrado")
    return db_imovel

@router.get("/{imovel_id}/visualizar")
def registrar_visualizacao(
    imovel_id: int,
    db: Session = Depends(database.get_db)
):
    """
    Endpoint para registrar quando alguém visualiza um imóvel
    (não requer autenticação)
    """
    imovel = crud.incrementar_visualizacao(db, imovel_id=imovel_id)
    if not imovel:
        raise HTTPException(status_code=404, detail="Imóvel não encontrado")
    
    return {"message": "Visualização registrada", "visualizacoes": imovel.visualizacoes}

@router.put("/{imovel_id}", response_model=schemas.Imovel)
def update_imovel(
    imovel_id: int,
    imovel_update: schemas.ImovelUpdate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_imovel = crud.get_imovel(db, imovel_id=imovel_id)
    if db_imovel is None:
        raise HTTPException(status_code=404, detail="Imóvel não encontrado")
    
    if db_imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.update_imovel(db, imovel_id=imovel_id, imovel_update=imovel_update)

@router.delete("/{imovel_id}")
def delete_imovel(
    imovel_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_imovel = crud.get_imovel(db, imovel_id=imovel_id)
    if db_imovel is None:
        raise HTTPException(status_code=404, detail="Imóvel não encontrado")
    
    if db_imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    crud.delete_imovel(db, imovel_id=imovel_id)
    return {"message": "Imóvel deletado com sucesso"}
