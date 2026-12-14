from my_project.models import User
from my_project.schemas import petResponse


class UserRepository:
    def __init__(self):
        self.__last_id = 0
        self.__table__ = dict[int, User]()
        
    async def save(self, user: User):
        user.id = self.__last_id
        self.__table__[self.__last_id] = user
        self.__last_id += 1
    
    async def get_by_id(self, id: int) -> User | None:
        return self.__table__.get(id)
    
    async def get_all(self) -> list[User]:
        
        return list(self.__table__.values())
    
    async def check_vse(self, login: str, email: str) -> bool:
        for existing_user in self.__table__.values():
            if existing_user.login == login or existing_user.email == email:
                return False
            return True
        
        
class PetsRepository:
    def __init__(self):
        self.__next__id = 1
        self.__table = dict[int, petResponse]()
    
    async def save(self, pet: petResponse):
        pet.id = self.__next_id
        self.__table[self.__next_id] = pet
        self.__next_id += 1
        
    async def get_by_id(self, id: int) -> petResponse | None:
        return self.__table.get(id)

    async def get_all(self) -> list[petResponse]:
        return list(self.__table.values())