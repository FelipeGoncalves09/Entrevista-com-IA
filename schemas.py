from pydantic import BaseModel
from datetime import datetime


class CriarUsuario(BaseModel):
    nome: str
    senha: str

    class Config:
            from_attributes = True

class LogarUsuario(BaseModel):
    nome: str
    senha: str

    class Config:
            from_attributes = True

class UsuarioResponse(BaseModel):
    nome: str
      
    class Config:
                from_attributes = True
