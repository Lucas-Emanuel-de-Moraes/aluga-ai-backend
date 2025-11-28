from fastapi import Depends, HTTPException, status, Header, Query
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from . import crud, database, security, schemas

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def get_current_user(
    authorization: str = Header(None),
    token: str = Query(None),
    db: Session = Depends(get_db),
):
    """
    Dependency que obtém o usuário atual baseado no token JWT
    Aceita token tanto no header Authorization quanto na query
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    # Determinar de onde pegar o token
    if authorization:
        # Token no header
        if authorization.startswith('Bearer '):
            token_value = authorization[7:]
        else:
            token_value = authorization
    elif token:
        # Token na query
        token_value = token
    else:
        raise credentials_exception

    try:
        payload = jwt.decode(
            token_value, security.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        email: str = payload.get('sub')
        
        if email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = crud.get_usuario_by_email(db, email=email)
    if user is None:
        raise credentials_exception

    return user

async def get_current_active_user(
    current_user: schemas.Usuario = Depends(get_current_user),
):
    """
    Dependency que verifica se o usuário está ativo
    """
    return current_user
