# Aluga Aí - API

API para o sistema de intermediação de locações "Aluga Aí", desenvolvida com FastAPI, PostgreSQL e SQLAlchemy.

## 📋 Descrição

O Aluga Aí é uma plataforma que conecta locadores e locatários na cidade de Cáceres-MT, oferecendo transparência através de detalhes completos dos imóveis, sistema de chat integrado e avaliações.

## 🚀 Funcionalidades

### Gerenciamento de Usuários (RF01)
- ✅ Cadastro de usuários (Locador/Locatário)
- ✅ Login e autenticação JWT
- ✅ Perfil de usuário e edição
- ✅ Alternação entre perfis

### Gerenciamento de Imóveis (RF02)
- ✅ Cadastro de imóveis com endereço completo
- ✅ Listagem de imóveis disponíveis
- ✅ Visualização detalhada com fotos
- ✅ Atualização de status do imóvel

### Sistema de Busca e Favoritos (RF03)
- ✅ Busca de imóveis por localização, preço, etc.
- ✅ Sistema de favoritos
- ✅ Compartilhamento de imóveis

### Sistema de Chat (RF04)
- ✅ Início de conversas entre locador e locatário
- ✅ Troca de mensagens (texto, áudio, imagem, documento)
- ✅ Listagem de conversas em andamento

### Sistema de Avaliações (RF05)
- ✅ Avaliação de imóveis e usuários
- ✅ Comentários e sistema de estrelas (1-5)
- ✅ Visualização de avaliações

### Integração com Mapa (RF06)
- ✅ Localização exata através de coordenadas
- ✅ Visualização em mapa integrado

## 🛠 Tecnologias

- **Backend**: Python 3.12 + FastAPI
- **Banco de Dados**: PostgreSQL
- **ORM**: SQLAlchemy 2.0
- **Autenticação**: JWT (Python-JOSE)
- **Migrações**: Alembic
- **Senhas**: Bcrypt

## 📦 Instalação

### Pré-requisitos
- Python 3.12+
- PostgreSQL
- pip

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd aluga-ai-api