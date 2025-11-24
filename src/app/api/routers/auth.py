from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.app.api.deps import get_db
from src.app.schemas.schemas import UsuarioCreate, UsuarioRead, LoginSchema
from src.app.crud.users import get_by_email, create
from src.app.core.security import verify_password, create_access_token

router = APIRouter()


@router.post("/register", response_model=UsuarioRead)
def register(data: UsuarioCreate, db: Session = Depends(get_db)):
    if get_by_email(db, data.email):
        raise HTTPException(400, "E-mail já cadastrado.")
    return create(db, data.nome, data.email, data.senha)


@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = get_by_email(db, data.email)
    if not user or not verify_password(data.senha, user.senha_hash):
        raise HTTPException(400, "Credenciais inválidas.")

    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}
