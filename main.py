from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

from rota_usuario import auth_router
app.include_router(auth_router)
