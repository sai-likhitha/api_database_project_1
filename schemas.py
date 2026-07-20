from pydantic import BaseModel


class StudentCreate(BaseModel):

    name: str

    age: str


class StudentUpdate(BaseModel):

    name: str

    age: str


class StudentResponse(BaseModel):

    id:  int
    name: str

    age: str


    class Config:
        from_attributes = True