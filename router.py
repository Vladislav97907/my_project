from typing import Annotated, AsyncGenerator

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from my_project.schemas import (
    ArticleCreate,
    ArticleResponse,
    EmailResponse,
    PetCreate,
    PetResponse,
    StatusResponse,
    UserCreate,
    UserResponse,
)
from my_project.services import ArticleService, PetService, UserService

router = APIRouter()


def get_user_service(request: Request) -> UserService:
    return request.app.state.user_service


def get_pet_service(request: Request) -> PetService:
    return request.app.state.pets_service


def get_article_service(request: Request) -> ArticleService:
    return request.app.state.article_service


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
PetServiceDep = Annotated[PetService, Depends(get_pet_service)]
ArticleServiceDep = Annotated[ArticleService, Depends(get_article_service)]


async def get_session(
    request: Request,
) -> AsyncGenerator[AsyncSession, None]:
    async_session_maker: async_sessionmaker[AsyncSession] = (
        request.app.state.async_session_maker
    )

    async with async_session_maker() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]


@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")


@router.get("/email")
def get_email() -> EmailResponse:
    return EmailResponse(email="123@gmail.com")


@router.post("/users/{owner_id}/pets", status_code=status.HTTP_201_CREATED)
async def create_pet(
    owner_id: int,
    pet: PetCreate,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> int:
    created_pet = await pet_service.create_pet(owner_id, pet, session)
    return created_pet.id


@router.get("/users/{owner_id}/pets")
async def get_pets_by_owner(
    owner_id: int,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> list[PetResponse]:
    return await pet_service.get_pets_by_owner_id(owner_id, session)


@router.get("/pets/search")
async def search_pets(
    name: str,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> list[PetResponse]:
    return await pet_service.get_pets_by_name(name, session)


@router.get("/pets/{pet_id}")
async def get_pet(
    pet_id: int,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> PetResponse:
    return await pet_service.get_pet_by_id(pet_id, session)


@router.get("/pets")
async def get_all_pets(
    pet_service: PetServiceDep,
    session: SessionDep,
) -> list[PetResponse]:
    return await pet_service.get_all_pets(session)


@router.post("/signup", status_code=status.HTTP_201_CREATED)
async def signup(
    user: UserCreate,
    user_service: UserServiceDep,
    session: SessionDep,
) -> UserResponse:
    created_user = await user_service.signup(user, session)

    return UserResponse(
        name=created_user.name,
        email=created_user.email,
    )


@router.get("/users/id/{id}")
async def get_user_by_id(
    id: int,
    user_service: UserServiceDep,
    session: SessionDep,
) -> UserResponse:
    user = await user_service.get_by_id(id, session)

    return UserResponse(
        name=user.name,
        email=user.email,
    )


@router.get("/users")
async def get_all_users(
    user_service: UserServiceDep,
    session: SessionDep,
) -> list[UserResponse]:
    users = await user_service.get_all(session)

    return [
        UserResponse(name=user.name, email=user.email)
        for user in users
    ]


@router.post(
    "/users/{user_id}/articles",
    status_code=status.HTTP_201_CREATED,
)
async def create_article(
    user_id: int,
    body: ArticleCreate,
    session: SessionDep,
    service: ArticleServiceDep,
) -> ArticleResponse:
    article = await service.create(user_id, body, session)

    return ArticleResponse(
        id=article.id,
        title=article.title,
        content=article.content,
    )


@router.get(
    "/users/{user_id}/articles",
    status_code=status.HTTP_200_OK,
)
async def get_all_articles(
    user_id: int,
    session: SessionDep,
    service: ArticleServiceDep,
) -> list[ArticleResponse]:
    articles = await service.get_by_user(user_id, session)

    return [
        ArticleResponse(
            id=article.id,
            title=article.title,
            content=article.content,
        )
        for article in articles
    ]