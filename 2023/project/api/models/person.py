from datetime import date
from uuid import UUID

from annotated_types import MaxLen
from pydantic import BaseModel, RootModel
from pydantic.fields import Field
from typing_extensions import Annotated

type Stack = Annotated[str, MaxLen(32)]


class CreatePersonModel(BaseModel):
    nickname: Annotated[str, MaxLen(32)] = Field(alias="apelido")
    name: Annotated[str, MaxLen(100)] = Field(alias="nome")
    birthdate: date = Field(alias="nascimento")
    stack: list[Stack] | None = None


class PersonModel(CreatePersonModel):
    id: UUID


PersonListModel = RootModel[list[PersonModel]]
