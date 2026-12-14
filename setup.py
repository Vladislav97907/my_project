from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import engine
from my_project.bd import engine
from my_project.db import init_db
from my_project.repositories import UserRepository, PetsRepository
from my_project.router import router, users_database
from my_project.services import UserService, PetService

asynccontextmanager
async def lifespan(FastAPI) -> Generator[None, Any, None]:
    #инициализация
    yield
    #освобождение ресурсов
    await engine.dispose()

app: FastAPI = FastAPI()
user_repository: UserRepository = UserRepository()
app.state.user_service = UserService(user_repository)
pets_repository: PetsRepository = PetsRepository()
app.state.pets_service = PetService(pets_repository)
app.include_router(router)