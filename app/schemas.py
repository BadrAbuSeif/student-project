
from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    email: str
    age: int
    department: str | None = None


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None
    department: str | None = None


class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True
