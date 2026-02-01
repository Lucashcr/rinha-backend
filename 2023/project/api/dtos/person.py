from datetime import date
from typing import TypedDict
from uuid import UUID


class CreatePersonDTO(TypedDict):
    nickname: str
    name: str
    birthdate: date
    stack: list[str]


class PersonDTO(CreatePersonDTO):
    id: UUID
