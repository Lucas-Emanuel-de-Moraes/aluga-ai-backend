from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database, dependencies, schemas
from ..models import TipoUsuarioEnum  # ← Importe o enum do models

router = APIRouter()

@router.post("/", response_model=schemas.VisitaImovel)
def agendar_visita(
    visita: schemas.VisitaImovelCreate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Apenas LOCADORES podem agendar visitas
    if current_user.tipo_usuario != TipoUsuarioEnum.Locador:  # ← Alterado para Locador
        raise HTTPException(status_code=403, detail="Apenas locadores podem agendar visitas")
    
    # Verificar se o imóvel pertence ao locador
    imovel = crud.get_imovel(db, imovel_id=visita.id_imovel)
    if not imovel:
        raise HTTPException(status_code=404, detail="Imóvel não encontrado")
    
    if imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Você só pode agendar visitas para seus próprios imóveis")
    
    return crud.create_visita_imovel(db=db, visita=visita, locatario_id=visita.id_locatario)

@router.get("/imovel/{imovel_id}", response_model=List[schemas.VisitaImovel])
def get_visitas_imovel(
    imovel_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Apenas o locador pode ver as visitas do seu imóvel
    imovel = crud.get_imovel(db, imovel_id=imovel_id)
    if not imovel or imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.get_visitas_imovel(db, imovel_id=imovel_id, skip=skip, limit=limit)

@router.get("/minhas-visitas", response_model=List[schemas.VisitaImovel])
def get_minhas_visitas(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    # Locatário vê suas próprias visitas agendadas
    if current_user.tipo_usuario != TipoUsuarioEnum.Locatario:
        raise HTTPException(status_code=403, detail="Apenas locatários podem ver suas visitas")
    
    return crud.get_visitas_locatario(db, locatario_id=current_user.id_usuario, skip=skip, limit=limit)

@router.put("/{visita_id}", response_model=schemas.VisitaImovel)
def atualizar_visita(
    visita_id: int,
    visita_update: schemas.VisitaImovelUpdate,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_visita = crud.get_visita_imovel(db, visita_id=visita_id)
    if not db_visita:
        raise HTTPException(status_code=404, detail="Visita não encontrada")
    
    # Apenas o locador do imóvel pode atualizar o status da visita
    imovel = crud.get_imovel(db, imovel_id=db_visita.id_imovel)
    if not imovel or imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Não autorizado")
    
    return crud.update_visita_imovel(db, visita_id=visita_id, visita_update=visita_update)

@router.delete("/{visita_id}")
def cancelar_visita(
    visita_id: int,
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    db_visita = crud.get_visita_imovel(db, visita_id=visita_id)
    if not db_visita:
        raise HTTPException(status_code=404, detail="Visita não encontrada")
    
    # Apenas o locador do imóvel pode cancelar visitas
    imovel = crud.get_imovel(db, imovel_id=db_visita.id_imovel)
    if not imovel or imovel.id_locador != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="Apenas o locador pode cancelar visitas")
    
    crud.delete_visita_imovel(db, visita_id=visita_id)
    return {"message": "Visita cancelada com sucesso"}
