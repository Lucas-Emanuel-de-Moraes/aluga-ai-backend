from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, DECIMAL, Enum, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from .database import Base

class TipoUsuarioEnum(enum.Enum):
    Locador = "Locador"
    Locatario = "Locatario"

class StatusImovelEnum(enum.Enum):
    Disponivel = "Disponivel"
    Alugado = "Alugado"
    Inativo = "Inativo"

class TipoConteudoEnum(enum.Enum):
    Texto = "Texto"
    Audio = "Audio"
    Imagem = "Imagem"
    Documento = "Documento"

class TipoAvaliacaoEnum(enum.Enum):
    Locatario_para_Imovel = "Locatario_para_Imovel"
    Locatario_para_Locador = "Locatario_para_Locador"
    Locador_para_Locatario = "Locador_para_Locatario"

class StatusVisitaEnum(enum.Enum):
    Agendada = "Agendada"
    Realizada = "Realizada"
    Cancelada = "Cancelada"

class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(50), unique=True, index=True, nullable=False)
    senha_hash = Column(String(70), nullable=False)
    celular = Column(String(15))
    tipo_usuario = Column(Enum(TipoUsuarioEnum), nullable=False)
    biografia = Column(Text)
    data_cadastro = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    imoveis = relationship("Imovel", back_populates="locador")
    favoritos = relationship("Favorito", back_populates="locatario")
    chats_locador = relationship("Chat", foreign_keys="Chat.id_locador", back_populates="locador")
    chats_locatario = relationship("Chat", foreign_keys="Chat.id_locatario", back_populates="locatario")
    mensagens_enviadas = relationship("Mensagem", foreign_keys="Mensagem.id_remetente", back_populates="remetente")
    avaliacoes_feitas = relationship("Avaliacao", foreign_keys="Avaliacao.id_avaliador", back_populates="avaliador")
    avaliacoes_recebidas_usuario = relationship("Avaliacao", foreign_keys="Avaliacao.id_avaliado_usuario", back_populates="avaliado_usuario")

class Endereco(Base):
    __tablename__ = "enderecos"

    id_endereco = Column(Integer, primary_key=True, index=True)
    logradouro = Column(String(150), nullable=False)
    numero = Column(String(6), nullable=False)
    complemento = Column(String(100))
    bairro = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)
    estado = Column(String(2), nullable=False)
    cep = Column(String(10), nullable=False)
    latitude = Column(DECIMAL(10, 8))
    longitude = Column(DECIMAL(11, 8))

    # Relationships
    imoveis = relationship("Imovel", back_populates="endereco")

class Imovel(Base):
    __tablename__ = "imoveis"

    id_imovel = Column(Integer, primary_key=True, index=True)
    id_locador = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_endereco = Column(Integer, ForeignKey("enderecos.id_endereco"), nullable=False)
    descricao = Column(Text, nullable=False)
    preco = Column(DECIMAL(10, 2), nullable=False)
    status = Column(Enum(StatusImovelEnum), default=StatusImovelEnum.Disponivel)
    data_cadastro = Column(DateTime(timezone=True), server_default=func.now())
    
    # CAMPOS PARA MÉTRICAS - ATUALIZADOS COM nullable=False
    visualizacoes = Column(Integer, default=0, nullable=False, server_default='0')
    visitas_agendadas = Column(Integer, default=0, nullable=False, server_default='0')
    visitas_realizadas = Column(Integer, default=0, nullable=False, server_default='0')
    data_ultima_visita = Column(DateTime(timezone=True))
    interesse_count = Column(Integer, default=0, nullable=False, server_default='0')

    locador = relationship("Usuario", back_populates="imoveis")
    endereco = relationship("Endereco", back_populates="imoveis")
    imagens = relationship("ImagemImovel", back_populates="imovel")
    favoritos = relationship("Favorito", back_populates="imovel")
    chats = relationship("Chat", back_populates="imovel")
    avaliacoes = relationship("Avaliacao", back_populates="avaliado_imovel")

class ImagemImovel(Base):
    __tablename__ = "imagens_imovel"

    id_imagem = Column(Integer, primary_key=True, index=True)
    id_imovel = Column(Integer, ForeignKey("imoveis.id_imovel"), nullable=False)
    filename = Column(String(255), nullable=False)
    url = Column(String(500), nullable=False)
    orden = Column(Integer, default=0, nullable=False, server_default='0')  # ← Também protegido

    # Relationships
    imovel = relationship("Imovel", back_populates="imagens")

class Favorito(Base):
    __tablename__ = "favoritos"

    id_favorito = Column(Integer, primary_key=True, index=True)
    id_locatario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_imovel = Column(Integer, ForeignKey("imoveis.id_imovel"), nullable=False)
    data_favoritado = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    locatario = relationship("Usuario", back_populates="favoritos")
    imovel = relationship("Imovel", back_populates="favoritos")

class Chat(Base):
    __tablename__ = "chats"

    id_chat = Column(Integer, primary_key=True, index=True)
    id_locador = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_locatario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_imovel = Column(Integer, ForeignKey("imoveis.id_imovel"), nullable=False)
    data_inicio = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    locador = relationship("Usuario", foreign_keys=[id_locador], back_populates="chats_locador")
    locatario = relationship("Usuario", foreign_keys=[id_locatario], back_populates="chats_locatario")
    imovel = relationship("Imovel", back_populates="chats")
    mensagens = relationship("Mensagem", back_populates="chat")

class Mensagem(Base):
    __tablename__ = "mensagens"

    id_mensagem = Column(Integer, primary_key=True, index=True)
    id_chat = Column(Integer, ForeignKey("chats.id_chat"), nullable=False)
    id_remetente = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    conteudo = Column(Text, nullable=False)
    tipo_conteudo = Column(Enum(TipoConteudoEnum), default=TipoConteudoEnum.Texto)
    data_envio = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    chat = relationship("Chat", back_populates="mensagens")
    remetente = relationship("Usuario", foreign_keys=[id_remetente], back_populates="mensagens_enviadas")

class Avaliacao(Base):
    __tablename__ = "avaliacoes"

    id_avaliacao = Column(Integer, primary_key=True, index=True)
    id_avaliador = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_avaliado_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"))
    id_avaliado_imovel = Column(Integer, ForeignKey("imoveis.id_imovel"))
    estrelas = Column(Integer, nullable=False)
    comentario = Column(Text)
    tipo_avaliacao = Column(Enum(TipoAvaliacaoEnum), nullable=False)
    data_avaliacao = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    avaliador = relationship("Usuario", foreign_keys=[id_avaliador], back_populates="avaliacoes_feitas")
    avaliado_usuario = relationship("Usuario", foreign_keys=[id_avaliado_usuario], back_populates="avaliacoes_recebidas_usuario")
    avaliado_imovel = relationship("Imovel", back_populates="avaliacoes")

class VisitaImovel(Base):
    __tablename__ = "visitas_imovel"

    id_visita = Column(Integer, primary_key=True, index=True)
    id_imovel = Column(Integer, ForeignKey("imoveis.id_imovel"), nullable=False)
    id_locatario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    data_agendada = Column(DateTime(timezone=True), nullable=False)
    data_realizada = Column(DateTime(timezone=True))
    
    status = Column(Enum(StatusVisitaEnum), default=StatusVisitaEnum.Agendada)
    
    observacoes = Column(Text)
    data_criacao = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    imovel = relationship("Imovel")
    locatario = relationship("Usuario")
