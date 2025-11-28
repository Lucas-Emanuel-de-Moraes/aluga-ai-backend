from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr
import enum
from .models import TipoUsuarioEnum, StatusImovelEnum, TipoConteudoEnum, TipoAvaliacaoEnum, StatusVisitaEnum


# Usuario Schemas
class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr
    celular: Optional[str] = None
    tipo_usuario: TipoUsuarioEnum  # ← Agora usa o enum do models
    biografia: Optional[str] = None

class UsuarioCreate(UsuarioBase):
    senha: str

class UsuarioUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    celular: Optional[str] = None
    biografia: Optional[str] = None

class Usuario(UsuarioBase):
    id_usuario: int
    data_cadastro: datetime

    class Config:
        from_attributes = True

# Endereco Schemas
class EnderecoBase(BaseModel):
    logradouro: str
    numero: str
    complemento: Optional[str] = None
    bairro: str
    cidade: str
    estado: str
    cep: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class EnderecoCreate(EnderecoBase):
    pass

class EnderecoUpdate(BaseModel):
    logradouro: Optional[str] = None
    numero: Optional[str] = None
    complemento: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class Endereco(EnderecoBase):
    id_endereco: int

    class Config:
        from_attributes = True

class ImovelBase(BaseModel):
    descricao: str
    preco: float
    status: StatusImovelEnum = StatusImovelEnum.Disponivel  # ← Enum do models
    visualizacoes: Optional[int] = 0
    visitas_agendadas: Optional[int] = 0
    visitas_realizadas: Optional[int] = 0
    interesse_count: Optional[int] = 0

class ImovelCreate(ImovelBase):
    id_endereco: int

class ImovelUpdate(BaseModel):
    descricao: Optional[str] = None
    preco: Optional[float] = None
    status: Optional[StatusImovelEnum] = None  # ← Enum do models
    # Campos que podem ser atualizados
    visualizacoes: Optional[int] = None
    visitas_agendadas: Optional[int] = None
    visitas_realizadas: Optional[int] = None
    interesse_count: Optional[int] = None

class Imovel(ImovelBase):
    id_imovel: int
    id_locador: int
    id_endereco: int
    data_cadastro: datetime
    data_ultima_visita: Optional[datetime] = None
    total_favoritos: Optional[int] = 0
    media_avaliacoes: Optional[float] = 0.0

    class Config:
        from_attributes = True

# ImagemImovel Schemas
class ImagemImovelBase(BaseModel):
    filename: str
    url: str
    orden: Optional[int] = None

class ImagemImovelCreate(ImagemImovelBase):
    id_imovel: int

class ImagemImovelUpdate(BaseModel):
    orden: Optional[int] = None

class ImagemImovel(ImagemImovelBase):
    id_imagem: int
    id_imovel: int

    class Config:
        from_attributes = True

# Favorito Schemas
class FavoritoBase(BaseModel):
    id_imovel: int

class FavoritoCreate(FavoritoBase):
    pass

class Favorito(FavoritoBase):
    id_favorito: int
    id_locatario: int
    data_favoritado: datetime
    imovel: Optional[Imovel] = None

    class Config:
        from_attributes = True

# Chat Schemas
class ChatBase(BaseModel):
    id_imovel: int
    id_locatario: int

class ChatCreate(ChatBase):
    pass

class Chat(ChatBase):
    id_chat: int
    id_locador: int
    data_inicio: datetime
    imovel: Optional[Imovel] = None
    locador: Optional[Usuario] = None
    locatario: Optional[Usuario] = None

    class Config:
        from_attributes = True

# Mensagem Schemas
class MensagemBase(BaseModel):
    conteudo: str
    tipo_conteudo: TipoConteudoEnum = TipoConteudoEnum.Texto  # ← Enum do models

class MensagemCreate(MensagemBase):
    id_chat: int

class MensagemUpdate(BaseModel):
    conteudo: Optional[str] = None
    tipo_conteudo: Optional[TipoConteudoEnum] = None  # ← Enum do models

class Mensagem(MensagemBase):
    id_mensagem: int
    id_chat: int
    id_remetente: int
    data_envio: datetime
    remetente: Optional[Usuario] = None

    class Config:
        from_attributes = True

# Avaliacao Schemas
class AvaliacaoBase(BaseModel):
    estrelas: int
    comentario: Optional[str] = None
    tipo_avaliacao: TipoAvaliacaoEnum  # ← Enum do models

class AvaliacaoCreate(AvaliacaoBase):
    id_avaliado_usuario: Optional[int] = None
    id_avaliado_imovel: Optional[int] = None

class AvaliacaoUpdate(BaseModel):
    estrelas: Optional[int] = None
    comentario: Optional[str] = None

class Avaliacao(AvaliacaoBase):
    id_avaliacao: int
    id_avaliador: int
    id_avaliado_usuario: Optional[int] = None
    id_avaliado_imovel: Optional[int] = None
    data_avaliacao: datetime
    avaliador: Optional[Usuario] = None
    avaliado_usuario: Optional[Usuario] = None
    avaliado_imovel: Optional[Imovel] = None

    class Config:
        from_attributes = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
    usuario: Usuario

class LoginRequest(BaseModel):
    email: EmailStr
    senha: str

# Visitas schema
class VisitaImovelBase(BaseModel):
    data_agendada: datetime
    observacoes: Optional[str] = None

class VisitaImovelCreate(VisitaImovelBase):
    id_imovel: int
    id_locatario: int

class VisitaImovelUpdate(BaseModel):
    data_agendada: Optional[datetime] = None
    data_realizada: Optional[datetime] = None
    status: Optional[StatusVisitaEnum] = None  # ← Enum do models
    observacoes: Optional[str] = None

class VisitaImovel(VisitaImovelBase):
    id_visita: int
    id_imovel: int
    id_locatario: int
    data_realizada: Optional[datetime] = None
    status: StatusVisitaEnum  # ← Enum do models
    data_criacao: datetime

    class Config:
        from_attributes = True
