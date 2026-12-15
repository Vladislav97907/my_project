from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from my_project.models import Pet, User


class UserRepository:
    def __init__(self): ...

    async def save(self, user: User, session: AsyncSession):
        session.add(user)
        await session.commit()

    async def exists_by_id(self, id: int, session: AsyncSession) -> bool:
        q = select(User).where(User.id == id)
        s = await session.execute(q)
        return s.scalar_one_or_none() is not None

    async def get_by_id(self, id: int, session: AsyncSession) -> User | None:
        return await session.get(User, id)

    async def get_all(self, session: AsyncSession) -> list[User]:
        q = select(User).order_by(User.id)
        s = await session.execute(q)
        return list(s.scalars().all())

    async def check_unique(
        self, login: str, email: str, session: AsyncSession
    ) -> bool:
        q = select(User).where(
            (User.login == login) | (User.email == email)
        )
        result = await session.execute(q)
        return result.scalars().first() is None


class PetsRepository:
    def __init__(self): ...

    async def save(self, pet: Pet, session: AsyncSession):
        session.add(pet)
        await session.commit()
        await session.refresh(pet)

    async def get_by_id(self, id: int, session: AsyncSession) -> Pet | None:
        return await session.get(Pet, id)

    async def get_all(self, session: AsyncSession) -> list[Pet]:
        q = select(Pet).order_by(Pet.id)
        s = await session.execute(q)
        return list(s.scalars().all())

    async def get_by_name(self, name: str, session: AsyncSession) -> list[Pet]:
        q = select(Pet).where(Pet.name == name)
        s = await session.execute(q)
        return list(s.scalars().all())