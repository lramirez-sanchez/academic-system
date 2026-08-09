from datetime import date
from pydantic import BaseModel


class Student(BaseModel):
    id: int
    name: str
    email: str
    birth_date: date