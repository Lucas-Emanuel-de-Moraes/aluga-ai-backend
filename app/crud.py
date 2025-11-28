from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
import os
from . import models, schemas, security
from fastapi import HTTPException
from .models import TipoUsuarioEnum, StatusImovelEnum, TipoConteudoEnum, TipoAvaliacaoEnum, StatusVisitaEnum

# CRUD Usuarios
def get_usuario(db: Session, usuario_id: int):
    return db.query(models.Usuario).filter(models.Usuario.id_usuario == usuario_id).first()

def get_usuario_by_email(db: Session, email: str):
    return db.query(models.Usuario).filter(models.Usuario.email == email).first()

def get_usuarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Usuario).offset(skip).limit(limit).all()

def create_usuario(db: Session, usuario: schemas.UsuarioCreate):
    hashed_password = security.get_password_hash(usuario.senha)
    db_usuario = models.Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha_hash=hashed_password,
        celular=usuario.celular,
        tipo_usuario=usuario.tipo_usuario,
        biografia=usuario.biografia
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario

def update_usuario(db: Session, usuario_id: int, usuario_update: schemas.UsuarioUpdate):
    db_usuario = db.query(models.Usuario).filter(models.Usuario.id_usuario == usuario_id).first()
    if db_usuario:
        update_data = usuario_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_usuario, key, value)
        db.commit()
        db.refresh(db_usuario)
    return db_usuario

def delete_usuario(db: Session, usuario_id: int):
    db_usuario = db.query(models.Usuario).filter(models.Usuario.id_usuario == usuario_id).first()
    if db_usuario:
        db.delete(db_usuario)
        db.commit()
    return db_usuario

def authenticate_usuario(db: Session, email: str, senha: str):
    usuario = get_usuario_by_email(db, email=email)
    if not usuario:
        return False
    if not security.verify_password(senha, usuario.senha_hash):
        return False
    return usuario

# CRUD Enderecos
def get_endereco(db: Session, endereco_id: int):
    return db.query(models.Endereco).filter(models.Endereco.id_endereco == endereco_id).first()

def get_enderecos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Endereco).offset(skip).limit(limit).all()

def create_endereco(db: Session, endereco: schemas.EnderecoCreate):
    db_endereco = models.Endereco(**endereco.dict())
    db.add(db_endereco)
    db.commit()
    db.refresh(db_endereco)
    return db_endereco

def update_endereco(db: Session, endereco_id: int, endereco_update: schemas.EnderecoUpdate):
    db_endereco = db.query(models.Endereco).filter(models.Endereco.id_endereco == endereco_id).first()
    if db_endereco:
        update_data = endereco_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_endereco, key, value)
        db.commit()
        db.refresh(db_endereco)
    return db_endereco

def delete_endereco(db: Session, endereco_id: int):
    db_endereco = db.query(models.Endereco).filter(models.Endereco.id_endereco == endereco_id).first()
    if db_endereco:
        db.delete(db_endereco)
        db.commit()
    return db_endereco

# CRUD Imoveis
def get_imovel(db: Session, imovel_id: int):
    return db.query(models.Imovel).filter(models.Imovel.id_imovel == imovel_id).first()

def get_imoveis(db: Session, skip: int = 0, limit: int = 100, locador_id: Optional[int] = None):
    query = db.query(models.Imovel)
    if locador_id:
        query = query.filter(models.Imovel.id_locador == locador_id)
    return query.offset(skip).limit(limit).all()

def create_imovel(db: Session, imovel: schemas.ImovelCreate, locador_id: int):
    db_imovel = models.Imovel(
        id_locador=locador_id,
        id_endereco=imovel.id_endereco,
        descricao=imovel.descricao,
        preco=imovel.preco,
        status=imovel.status
    )
    db.add(db_imovel)
    db.commit()
    db.refresh(db_imovel)
    return db_imovel

def update_imovel(db: Session, imovel_id: int, imovel_update: schemas.ImovelUpdate):
    db_imovel = db.query(models.Imovel).filter(models.Imovel.id_imovel == imovel_id).first()
    if db_imovel:
        update_data = imovel_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_imovel, key, value)
        db.commit()
        db.refresh(db_imovel)
    return db_imovel

def delete_imovel(db: Session, imovel_id: int):
    db_imovel = db.query(models.Imovel).filter(models.Imovel.id_imovel == imovel_id).first()
    if db_imovel:
        db.delete(db_imovel)
        db.commit()
    return db_imovel

# CRUD ImagensImovel
def get_imagem_imovel(db: Session, imagem_id: int):
    return db.query(models.ImagemImovel).filter(models.ImagemImovel.id_imagem == imagem_id).first()

def get_imagens_imovel(db: Session, imovel_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.ImagemImovel).filter(models.ImagemImovel.id_imovel == imovel_id).order_by(models.ImagemImovel.orden).offset(skip).limit(limit).all()

def create_imagem_imovel(db: Session, imagem: schemas.ImagemImovelCreate):
    db_imagem = models.ImagemImovel(
        id_imovel=imagem.id_imovel,
        filename=imagem.filename,
        url=imagem.url,
        orden=imagem.orden
    )
    db.add(db_imagem)
    db.commit()
    db.refresh(db_imagem)
    return db_imagem

def update_imagem_imovel(db: Session, imagem_id: int, imagem_update: schemas.ImagemImovelUpdate):
    db_imagem = db.query(models.ImagemImovel).filter(models.ImagemImovel.id_imagem == imagem_id).first()
    if db_imagem:
        update_data = imagem_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_imagem, key, value)
        db.commit()
        db.refresh(db_imagem)
    return db_imagem

def delete_imagem_imovel(db: Session, imagem_id: int):
    db_imagem = db.query(models.ImagemImovel).filter(models.ImagemImovel.id_imagem == imagem_id).first()
    if db_imagem:
        # Deletar também o arquivo físico
        file_path = os.path.join("uploads/imoveis", db_imagem.filename)
        if os.path.exists(file_path):
            os.remove(file_path)
        db.delete(db_imagem)
        db.commit()
    return db_imagem

# CRUD Favoritos
def get_favorito(db: Session, favorito_id: int):
    return db.query(models.Favorito).filter(models.Favorito.id_favorito == favorito_id).first()

def get_favoritos_usuario(db: Session, locatario_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Favorito).filter(models.Favorito.id_locatario == locatario_id).offset(skip).limit(limit).all()

def create_favorito(db: Session, favorito: schemas.FavoritoCreate, locatario_id: int):
    # Verificar se o usuário é locatário (opcional - dupla verificação)
    usuario = get_usuario(db, usuario_id=locatario_id)
    if usuario and usuario.tipo_usuario != TipoUsuarioEnum.Locatario:  # ← Agora usa o enum
        raise HTTPException(status_code=403, detail="Apenas locatários podem favoritar imóveis")
    
    db_favorito = models.Favorito(
        id_locatario=locatario_id,
        id_imovel=favorito.id_imovel
    )
    db.add(db_favorito)
    db.commit()
    db.refresh(db_favorito)
    return db_favorito

def delete_favorito(db: Session, favorito_id: int):
    db_favorito = db.query(models.Favorito).filter(models.Favorito.id_favorito == favorito_id).first()
    if db_favorito:
        db.delete(db_favorito)
        db.commit()
    return db_favorito

# CRUD Chats
def get_chat(db: Session, chat_id: int):
    return db.query(models.Chat).filter(models.Chat.id_chat == chat_id).first()

def get_chats_usuario(db: Session, usuario_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Chat).filter(
        (models.Chat.id_locador == usuario_id) | (models.Chat.id_locatario == usuario_id)
    ).offset(skip).limit(limit).all()

def create_chat(db: Session, chat: schemas.ChatCreate, locador_id: int):
    # Verificar se o locatário existe e é realmente um locatário
    locatario = get_usuario(db, usuario_id=chat.id_locatario)
    if not locatario:
        raise HTTPException(status_code=404, detail="Locatário não encontrado")
    
    # Verificar se não é o mesmo usuário
    if locador_id == chat.id_locatario:
        raise HTTPException(status_code=403, detail="Não é possível iniciar um chat com você mesmo")
    
    # Verificar se já existe um chat entre esses usuários para este imóvel
    existing_chat = db.query(models.Chat).filter(
        models.Chat.id_locador == locador_id,
        models.Chat.id_locatario == chat.id_locatario,
        models.Chat.id_imovel == chat.id_imovel
    ).first()
    
    if existing_chat:
        return existing_chat  # Retorna o chat existente em vez de criar um novo
    
    db_chat = models.Chat(
        id_locador=locador_id,
        id_locatario=chat.id_locatario,
        id_imovel=chat.id_imovel
    )
    db.add(db_chat)
    db.commit()
    db.refresh(db_chat)
    return db_chat

def delete_chat(db: Session, chat_id: int):
    db_chat = db.query(models.Chat).filter(models.Chat.id_chat == chat_id).first()
    if db_chat:
        db.delete(db_chat)
        db.commit()
    return db_chat

# CRUD Mensagens
def get_mensagem(db: Session, mensagem_id: int):
    return db.query(models.Mensagem).filter(models.Mensagem.id_mensagem == mensagem_id).first()

def get_mensagens_chat(db: Session, chat_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Mensagem).filter(models.Mensagem.id_chat == chat_id).offset(skip).limit(limit).all()

def create_mensagem(db: Session, mensagem: schemas.MensagemCreate, remetente_id: int):
    db_mensagem = models.Mensagem(
        id_chat=mensagem.id_chat,
        id_remetente=remetente_id,
        conteudo=mensagem.conteudo,
        tipo_conteudo=mensagem.tipo_conteudo
    )
    db.add(db_mensagem)
    db.commit()
    db.refresh(db_mensagem)
    return db_mensagem

def update_mensagem(db: Session, mensagem_id: int, mensagem_update: schemas.MensagemUpdate):
    db_mensagem = db.query(models.Mensagem).filter(models.Mensagem.id_mensagem == mensagem_id).first()
    if db_mensagem:
        update_data = mensagem_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_mensagem, key, value)
        db.commit()
        db.refresh(db_mensagem)
    return db_mensagem

def delete_mensagem(db: Session, mensagem_id: int):
    db_mensagem = db.query(models.Mensagem).filter(models.Mensagem.id_mensagem == mensagem_id).first()
    if db_mensagem:
        db.delete(db_mensagem)
        db.commit()
    return db_mensagem

# CRUD Avaliacoes
def get_avaliacao(db: Session, avaliacao_id: int):
    return db.query(models.Avaliacao).filter(models.Avaliacao.id_avaliacao == avaliacao_id).first()

def get_avaliacoes(db: Session, skip: int = 0, limit: int = 100, imovel_id: Optional[int] = None, usuario_id: Optional[int] = None):
    query = db.query(models.Avaliacao)
    if imovel_id:
        query = query.filter(models.Avaliacao.id_avaliado_imovel == imovel_id)
    if usuario_id:
        query = query.filter(models.Avaliacao.id_avaliado_usuario == usuario_id)
    return query.offset(skip).limit(limit).all()

def create_avaliacao(db: Session, avaliacao: schemas.AvaliacaoCreate, avaliador_id: int):
    db_avaliacao = models.Avaliacao(
        id_avaliador=avaliador_id,
        id_avaliado_usuario=avaliacao.id_avaliado_usuario,
        id_avaliado_imovel=avaliacao.id_avaliado_imovel,
        estrelas=avaliacao.estrelas,
        comentario=avaliacao.comentario,
        tipo_avaliacao=avaliacao.tipo_avaliacao
    )
    db.add(db_avaliacao)
    db.commit()
    db.refresh(db_avaliacao)
    return db_avaliacao

def update_avaliacao(db: Session, avaliacao_id: int, avaliacao_update: schemas.AvaliacaoUpdate):
    db_avaliacao = db.query(models.Avaliacao).filter(models.Avaliacao.id_avaliacao == avaliacao_id).first()
    if db_avaliacao:
        update_data = avaliacao_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_avaliacao, key, value)
        db.commit()
        db.refresh(db_avaliacao)
    return db_avaliacao

def delete_avaliacao(db: Session, avaliacao_id: int):
    db_avaliacao = db.query(models.Avaliacao).filter(models.Avaliacao.id_avaliacao == avaliacao_id).first()
    if db_avaliacao:
        db.delete(db_avaliacao)
        db.commit()
    return db_avaliacao

# CRUD VisitasImovel
def get_visita_imovel(db: Session, visita_id: int):
    return db.query(models.VisitaImovel).filter(models.VisitaImovel.id_visita == visita_id).first()

def get_visitas_imovel(db: Session, imovel_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.VisitaImovel).filter(models.VisitaImovel.id_imovel == imovel_id).offset(skip).limit(limit).all()

def get_visitas_locatario(db: Session, locatario_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.VisitaImovel).filter(models.VisitaImovel.id_locatario == locatario_id).offset(skip).limit(limit).all()

def create_visita_imovel(db: Session, visita: schemas.VisitaImovelCreate, locatario_id: int):
    # Verificar se o locatário existe
    locatario = get_usuario(db, usuario_id=locatario_id)
    if not locatario:
        raise HTTPException(status_code=404, detail="Locatário não encontrado")
    
    # Verificar se o locatário é realmente um locatário
    if locatario.tipo_usuario != TipoUsuarioEnum.Locatario:
        raise HTTPException(status_code=403, detail="Usuário informado não é um locatário")
    
    db_visita = models.VisitaImovel(
        id_imovel=visita.id_imovel,
        id_locatario=locatario_id,
        data_agendada=visita.data_agendada,
        observacoes=visita.observacoes
    )
    
    # Atualizar contador no imóvel
    imovel = get_imovel(db, visita.id_imovel)
    if imovel:
        # Garantir que os campos não sejam None
        if imovel.visitas_agendadas is None:
            imovel.visitas_agendadas = 0
        if imovel.interesse_count is None:
            imovel.interesse_count = 0
            
        imovel.visitas_agendadas += 1
        imovel.interesse_count += 1
    
    db.add(db_visita)
    db.commit()
    db.refresh(db_visita)
    return db_visita

def update_visita_imovel(db: Session, visita_id: int, visita_update: schemas.VisitaImovelUpdate):
    db_visita = db.query(models.VisitaImovel).filter(models.VisitaImovel.id_visita == visita_id).first()
    if db_visita:
        update_data = visita_update.dict(exclude_unset=True)
        
        # Se a visita foi realizada, atualizar contadores
        if 'status' in update_data and update_data['status'] == StatusVisitaEnum.Realizada:
            db_visita.data_realizada = func.now()
            
            imovel = get_imovel(db, db_visita.id_imovel)
            if imovel:
                # Garantir que os campos não sejam None
                if imovel.visitas_realizadas is None:
                    imovel.visitas_realizadas = 0
                    
                imovel.visitas_realizadas += 1
                imovel.data_ultima_visita = func.now()
        
        for key, value in update_data.items():
            setattr(db_visita, key, value)
        
        db.commit()
        db.refresh(db_visita)
    return db_visita

def delete_visita_imovel(db: Session, visita_id: int):
    db_visita = db.query(models.VisitaImovel).filter(models.VisitaImovel.id_visita == visita_id).first()
    if db_visita:
        # Atualizar contadores no imóvel
        imovel = get_imovel(db, imovel_id=db_visita.id_imovel)
        if imovel:
            # Garantir que os campos não sejam None
            if imovel.visitas_agendadas is None:
                imovel.visitas_agendadas = 0
            if imovel.interesse_count is None:
                imovel.interesse_count = 0
                
            imovel.visitas_agendadas = max(0, imovel.visitas_agendadas - 1)
            imovel.interesse_count = max(0, imovel.interesse_count - 1)
        
        db.delete(db_visita)
        db.commit()
    return db_visita

def incrementar_visualizacao(db: Session, imovel_id: int):
    imovel = get_imovel(db, imovel_id=imovel_id)
    if imovel:
        # Garantir que o campo não seja None
        if imovel.visualizacoes is None:
            imovel.visualizacoes = 0
            
        imovel.visualizacoes += 1
        db.commit()
    return imovel
