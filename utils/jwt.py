import os
from datetime import datetime, timedelta, timezone
from jose import jwt

SECRET_KEY = os.getenv("SECRET_KEY", "uma-chave-bem-grande-e-secreta") 

ALGORITHM = os.getenv("ALGORITHM", "HS256")

ACESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACESS_TOKEN_EXPIRE_MINUTES", "60"))

def criar_token(dados: dict):
    dados_token = dados.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACESS_TOKEN_EXPIRE_MINUTES
    )

    dados_token.update({"exp": expire})

    token = jwt.encode(
        dados_token,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token