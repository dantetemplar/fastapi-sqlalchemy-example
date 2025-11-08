from typing import Final

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import User


class UserRepository:
    async def create(self, session: AsyncSession, email: str, name: str) -> User:
        user = User(email=email, name=name)
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user

    async def get_by_id(self, session: AsyncSession, user_id: int) -> User | None:
        result = await session.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_all(self, session: AsyncSession) -> list[User]:
        result = await session.execute(select(User))
        return list(result.scalars().all())

    async def update(
        self,
        session: AsyncSession,
        user_id: int,
        email: str | None = None,
        name: str | None = None,
    ) -> User | None:
        user = await self.get_by_id(session, user_id)
        if not user:
            return None
        if email is not None:
            user.email = email
        if name is not None:
            user.name = name
        await session.commit()
        await session.refresh(user)
        return user

    async def delete(self, session: AsyncSession, user_id: int) -> bool:
        user = await self.get_by_id(session, user_id)
        if not user:
            return False
        await session.delete(user)
        await session.commit()
        return True


user_repository: Final[UserRepository] = UserRepository()
