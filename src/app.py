from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status

from .database import Base, engine
from .dependencies import SessionDep
from .repository import user_repository
from .schemas import UserIn, UserOut, UserUpdate


@asynccontextmanager
async def lifespan(_app: FastAPI):
    async with engine.begin() as conn:  # use alembic in production
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="Common Pattern: FastAPI + async SQLAlchemy 2.0",
    lifespan=lifespan,
    swagger_ui_parameters={"tryItOutEnabled": True, "displayRequestDuration": True},
)


# ---------- Routes ----------
@app.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserIn, session: SessionDep) -> UserOut:
    user = await user_repository.create(session, email=payload.email, name=payload.name or "")
    return UserOut.model_validate(user, from_attributes=True)


@app.get("/users")
async def list_users(session: SessionDep) -> list[UserOut]:
    users = await user_repository.get_all(session)
    return [UserOut.model_validate(user, from_attributes=True) for user in users]


@app.get("/users/{user_id}")
async def get_user(user_id: int, session: SessionDep) -> UserOut:
    user = await user_repository.get_by_id(session, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="not found")
    return UserOut.model_validate(user, from_attributes=True)


@app.patch("/users/{user_id}")
async def update_user(user_id: int, payload: UserUpdate, session: SessionDep) -> UserOut:
    user = await user_repository.update(session, user_id, email=payload.email, name=payload.name)
    if not user:
        raise HTTPException(status_code=404, detail="not found")
    return UserOut.model_validate(user, from_attributes=True)


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, session: SessionDep) -> None:
    deleted = await user_repository.delete(session, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="not found")
