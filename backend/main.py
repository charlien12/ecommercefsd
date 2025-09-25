from fastapi import FastAPI
from models import users
from db import database
from routers import auth_routers

users.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="FastAPI Notes with Auth & SOLID")

app.include_router(auth_routers.router)
