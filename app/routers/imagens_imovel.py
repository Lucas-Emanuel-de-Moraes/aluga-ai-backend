from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas

router = APIRouter()

@router.post("/", response_model=schemas.ImagemImovel)
def create_imagem_imovel(
    imagem: schemas.ImagemImovelCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    print(f"🔍 DEBUG - Usuário atual ID: {current_user.id_usuario}")
    print(f"🔍 DEBUG - Email do usuário: {current_user.email}")
    print(f"🔍 DEBUG - ID do imóvel recebido: {imagem.id_imovel}")
    
    # Verificar se o usuário é dono do imóvel
    imovel = crud.get_imovel(db, imovel_id=imagem.id_imovel)
    print(f"🔍 DEBUG - Imóvel encontrado: {imovel}")
    
    if imovel:
        print(f"🔍 DEBUG - Locador do imóvel: {imovel.id_locador}")
        print(f"🔍 DEBUG - Comparação: {imovel.id_locador} == {current_user.id_usuario} = {imovel.id_locador == current_user.id_usuario}")
    
    if not imovel:
        print("❌ DEBUG - Imóvel não encontrado")
        raise HTTPException(status_code=403, detail="Imóvel não encontrado")
    
    if imovel.id_locador != current_user.id_usuario:
        print("❌ DEBUG - Usuário não é o locador deste imóvel")
        raise HTTPException(status_code=403, detail="Não autorizado - Você não é o proprietário deste imóvel")
    
    print("✅ DEBUG - Autorização concedida, criando imagem...")
    return crud.create_imagem_imovel(db=db, imagem=imagem)

@router.get("/imovel/{imovel_id}", response_model=List[schemas.ImagemImovel])
def read_imagens_imovel(
    imovel_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db)
):
    return crud.get_imagens_imovel(db, imovel_id=imovel_id, skip=skip, limit=limit)

@router.get("/{imagem_id}", response_model=schemas.ImagemImovel)
def read_imagem_imovel(imagem_id: int, db: Session = Depends(database.get_db)):
    db_imagem = crud.get_imagem_imovel(db, imagem_id=imagem_id)
    if db_imagem is None:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    return db_imagem

@router.put("/{imagem_id}", response_model=schemas.ImagemImovel)
def update_imagem_imovel(
    imagem_id: int,
    imagem_update: schemas.ImagemImovelUpdate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_imagem = crud.get_imagem_imovel(db, imagem_id=imagem_id)
    if db_imagem is None:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    
    # Verificar se o usuário é dono do imóvel
    imovel = crud.get_imovel(db, imovel_id=db_imagem.id_imovel)
    if not imovel or imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.update_imagem_imovel(db, imagem_id=imagem_id, imagem_update=imagem_update)

@router.delete("/{imagem_id}")
def delete_imagem_imovel(
    imagem_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_imagem = crud.get_imagem_imovel(db, imagem_id=imagem_id)
    if db_imagem is None:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    
    # Verificar se o usuário é dono do imóvel
    imovel = crud.get_imovel(db, imovel_id=db_imagem.id_imovel)
    if not imovel or imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    crud.delete_imagem_imovel(db, imagem_id=imagem_id)
    return {"message": "Imagem deletada com sucesso"}
