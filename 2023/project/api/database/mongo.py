import os
from typing import Unpack
from uuid import UUID, uuid7

import pymongo
from bson.binary import Binary
from pymongo import AsyncMongoClient
from pymongo.errors import DuplicateKeyError

from api.dtos.person import CreatePersonDTO, PersonDTO

_client = AsyncMongoClient(
    host=os.getenv("MONGO_URL", "localhost"),
    maxPoolSize=50,
    maxConnecting=10,
)
_database = "rinha2023_test" if os.getenv("APP_ENV") else "rinha2023"
_db = _client.get_database(_database)
_collection = _db.get_collection("people")


class PersonRepository:
    @staticmethod
    async def create_indexes():
        await _collection.create_index(
            keys=[("id", pymongo.ASCENDING)],
            name="id_unique_idx",
            unique=True,
        )
        await _collection.create_index(
            keys=[("nickname", pymongo.ASCENDING)],
            name="nickname_unique_idx",
            unique=True,
        )
        await _collection.create_index(
            keys=[
                ("name", pymongo.TEXT),
                ("nickname", pymongo.TEXT),
                ("stack", pymongo.TEXT),
            ],
            name="text_search_idx",
        )

    async def count(self) -> int:
        return await _collection.count_documents(filter={})

    async def create(
        self,
        **person: Unpack[CreatePersonDTO],
    ) -> tuple[PersonDTO, None] | tuple[None, str]:
        id = uuid7()
        person_to_add = {
            **person,
            "birthdate": person["birthdate"].isoformat(),
        }

        try:
            await _collection.insert_one(
                {
                    "id": Binary.from_uuid(id),
                    **person_to_add,
                }
            )
        except DuplicateKeyError as e:
            return None, f"Duplicated {e.details}"

        return {"id": id, **person}, None

    async def get_by_id(self, id: UUID):
        return await _collection.find_one({"id": Binary.from_uuid(id)})

    async def filter_by_term(self, t: str):
        return await _collection.find(
            {"$text": {"$search": t}},
            limit=50,
        ).to_list()
