from pydantic import BaseModel, EmailStr


class SUserBase(BaseModel):
    first_name: str
    last_name: str
    surname: str | None = None
    email: EmailStr


class SUserCreate(SUserBase):
    password: str
    repeat_password: str


class SUserUpdate(SUserBase):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None


class SUserGet(SUserBase):
    id: int