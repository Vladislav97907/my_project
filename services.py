from os import login_tty

from fastapi import Depends, HTTPException

from my_project.repositories import UserRepository, PetsRepository
from my_project.models import User
from my_project.schemas import UserCreate, petResponse, PetCreate, UserRole
from starlette import status


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, user: UserCreate) -> User:
        all_users = await self.__user_repository.get_all()

        l_em = await self.__user_repository.check_vse(user.login, user.email)
        if not l_em:
            raise HTTPException(
                status.HTTP_409_CONFLICT, detail="Такой логин или email уже существует"
            )

        if len(all_users) == 0:
            role = UserRole.ADMIN
        else:
            role = UserRole.USER
        model = User(
            id=0,
            login=user.login,
            name=user.name,
            role=...,
            email=user.email,
            password=user.password,
        )
        await self.__user_repository.save(model)

        return model

    async def get_by_id(self, id: int) -> User:
        model = await self.__user_repository.get_by_id(id)
        if model is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found")
        return model

    async def get_all(self) -> list[User]:
        return await self.__user_repository.get_all()


class PetService:
    def __init__(self, pets_repository: PetsRepository):
        self.__pets_repository = pets_repository

    async def create_pet(self, pet: PetCreate) -> petResponse:
        model = petResponse(id=0, name=pet.name)
        await self.__pets_repository.save(model)
        return model

    async def get_pet_by_id(self, id: int) -> petResponse:
        model = await self.__pets_repository.get_by_id(id)
        if model is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Питомец не найден")
        return model

    async def get_all_pets(self) -> list[petResponse]:
        model = await self.__pets_repository.get_all()
        return model
