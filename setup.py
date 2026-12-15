from contextlib import asynccontextmanager

from fastapi import FastAPI

from my_project.db import engine, init_db, session
from my_project.repositories import PetsRepository, UserRepository
from my_project.router import router
from my_project.services import ArticleService, PetService, UserService


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.state.async_session_maker = session
user_repository = UserRepository()
app.state.user_service = UserService(user_repository)
app.state.article_service = ArticleService(user_repository)
pets_repository = PetsRepository()
app.state.pets_service = PetService(user_repository, pets_repository)
app.include_router(router)
