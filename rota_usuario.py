from fastapi import FastAPI, APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from schemas import CriarUsuario, LogarUsuario,UsuarioResponse
from banco import UsuarioDB, get_db
from autenticacao import create_access_token, get_current_user_id
#from auth import create_access_token, get_current_user_id

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
auth_router = APIRouter(prefix="/users", tags=["users"])

@auth_router.post("/cadastro", response_model=UsuarioResponse)
def cadastrarUsuario(usuario:CriarUsuario ,db:Session = Depends(get_db)):
    search = db.query(UsuarioDB).filter(UsuarioDB.nome == usuario.nome).first()

    if search is not None:
        raise HTTPException(status_code=409, detail="there is already a user with this name!")
    senha_hash = pwd_context.hash(usuario.senha)
    novo_usuario = UsuarioDB (
        nome = usuario.nome,
        senha_hash = senha_hash
    )

    db.add(novo_usuario)
    db.commit()
    return novo_usuario

#logar usuario

@auth_router.post("/login")
def logarUsuario(usuario:LogarUsuario, db:Session = Depends(get_db)):
    search = db.query(UsuarioDB).filter(UsuarioDB.nome == usuario.nome).first()
    if search is None:
        raise HTTPException(status_code=404, detail="User not Found!")
    password_check = pwd_context.verify(usuario.senha, search.senha_hash)
    if not password_check:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token ({"usuario_id": search.usuario_id})
    return {"token": token, "token_type": "bearer"}

@auth_router.delete("/deletar/{id}/", response_model=UsuarioResponse)
def DeletarUsuario(id:int,current_user = Depends(get_current_user_id),db:Session = Depends(get_db)):
    if current_user != id:
            raise HTTPException(status_code="404", detail="deu pobrema")
    search = db.query(UsuarioDB).filter(UsuarioDB.usuario_id == id).first()

    db.delete(search)
    db.commit()

    return {search}
#atualizar: 