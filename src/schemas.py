from pydantic import BaseModel


class UserIn(BaseModel):
    email: str
    name: str | None = ""


class UserUpdate(BaseModel):
    email: str | None = None
    name: str | None = None


class UserOut(BaseModel):
    id: int
    email: str
    name: str
