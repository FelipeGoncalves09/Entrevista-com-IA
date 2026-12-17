from sqlalchemy import  Float,Integer, Boolean, String,Column, create_engine,delete,ForeignKey, DateTime
from sqlalchemy.orm import sessionmaker,declarative_base,Session,relationship

DATABASE_URL = "sqlite:///./entrevista.db" 
#
# ---  Cria, conversa e traduz para o banco de dados ---
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
local_session = sessionmaker(bind=engine)
base = declarative_base()

class UsuarioDB(base):
    __tablename__ = "usuarios"

    usuario_id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)
    nome = Column(String, nullable=False)
    senha_hash = Column(String, nullable=False)
    #curriculos = relationship("CurriculoDB", back_populates="usuario")
    #entrevistas = relationship("EntrevistaDB", back_populates="usuario")
    #vagas = relationship("VagaDB", back_populates="usuario")


'''class CurriculoDB(base):
    __tablename__ = "curriculos"

    curriculo_id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)
    descricao = Column(String, nullable=False)
    dados_json = #nao sei como seria
    usuario = relationship("UsuarioDB", back_populates="curriculos")

class VagaDB(base):
    __tablename__ = "vagas"

    vaga_id = Column
    titulo = Column
    descricao = Column
    dados_json = Column'''


base.metadata.create_all(bind=engine)

# --- Sessão responsavel por abrir conexao para o banco, entregar e fechar idendependentemente do que houver ---
def get_db():
    db = local_session()
    try:
        yield db
    finally:
        db.close()
