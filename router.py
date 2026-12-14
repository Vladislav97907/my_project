from collections import UserString
from typing import Annotated
from fastapi import APIRouter, status, Depends, Request
from my_project.schemas import StatusResponse, UserResponse, emailResponse, PetCreate, petResponse, UserCreate
from fastapi.exceptions import HTTPException
from starlette.status import HTTP_201_CREATED, HTTP_409_CONFLICT
from my_project.models import User
from fastapi.exceptions import HTTPException
from my_project.services import UserService, PetService

router = APIRouter()
users_database = dict[str, User]()
pets_database: dict[str, petResponse] = {}
next_pet_id = 1

def get_user_service(request: Request) -> UserService:
    return request.app.state.user_service


def get_pet_service(request: Request) -> PetService:
    return request.app.state.pets_service


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
PetServiceDep = Annotated[PetService, Depends(get_pet_service)]


@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")


@router.get("/email")
def get_email() -> emailResponse:
    return emailResponse(email="123@gmail.com")


def signup_legacy(user: User):
    if user.login in users_database:
        raise HTTPException(HTTP_409_CONFLICT)

    users_database[user.login] = user


@router.get("/users/{login}")
def get_user(login: str) -> UserResponse:
    if login not in users_database:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    user = users_database[login]
    return UserResponse(name=user.name, email=user.email)


@router.post("/pets", status_code=201)
async def create_pet(pet: PetCreate, pet_service: PetServiceDep) -> int:
    create_pet_response = await pet_service.create_pet(pet)
    return create_pet_response.id


@router.get("/pets/{pet_id}")
async def get_pet(pet_id: int, pet_service: PetServiceDep) -> petResponse:
    model = await pet_service.get_pet_by_id(pet_id)
    return model


@router.get("/pets")
async def get_all_pets(pet_service: PetServiceDep) -> list[petResponse]:
    return await pet_service.get_all_pets()


@router.post(
    "/signup",
    status_code=HTTP_201_CREATED,
)
async def signup(user: UserCreate, user_service: UserServiceDep) -> UserResponse:
    create_user_response = await user_service.signup(user)
    return UserResponse(
        name=create_user_response.name,
        email=create_user_response.email,
    )


@router.get("/users/id/{id}")
async def get_user_by_id(id: int, user_service: UserServiceDep) -> UserResponse:
    user = await user_service.get_by_id(id)
    return UserResponse(
        name=user.name,
        email=user.email,
    )


@router.get("/users")
async def get_all_users(user_service: UserServiceDep) -> list[UserResponse]:
    users = await user_service.get_all()
    return [UserResponse(name=user.name, email=user.email) for user in users]