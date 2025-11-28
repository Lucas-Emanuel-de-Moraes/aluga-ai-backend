# app/routers/uploads.py
import os
import uuid
import shutil
from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from .. import crud, database, dependencies, schemas

router = APIRouter(prefix="/uploads", tags=["uploads"])

# Diretório onde as imagens serão salvas
UPLOAD_DIR = "uploads/imoveis"

# Criar diretório se não existir
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/imagens-imovel")
async def upload_imagem_imovel(
    file: UploadFile = File(...),
    db: Session = Depends(database.get_db),
    current_user: schemas.Usuario = Depends(dependencies.get_current_active_user)
):
    """
    Upload de imagem para um imóvel
    """
    # Validar se é imagem
    if not file.content_type.startswith('image/'):
        raise HTTPException(400, "Apenas imagens são permitidas")
    
    # Validar tamanho do arquivo (máximo 5MB)
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)
    
    if file_size > 5 * 1024 * 1024:
        raise HTTPException(400, "Arquivo muito grande. Máximo 5MB")
    
    # Gerar nome único para o arquivo
    file_extension = file.filename.split('.')[-1] if '.' in file.filename else 'jpg'
    filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    # Salvar arquivo
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return {
        "filename": filename,
        "url": f"/api/uploads/{filename}",
        "content_type": file.content_type,
        "size": file_size
    }

@router.get("/{filename}")
async def get_imagem(filename: str):
    """
    Buscar imagem pelo filename
    """
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(404, "Imagem não encontrada")
    
    return FileResponse(file_path)
