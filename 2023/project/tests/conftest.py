import os

import pytest
from fastapi.testclient import TestClient
from pymongo import MongoClient

from api.main import app

os.environ["APP_ENV"] = "TESTING"


@pytest.fixture
def client():
    return TestClient(app)


mongo_client = MongoClient(host=os.getenv("MONGO_URL", "localhost"))
db = mongo_client.get_database("rinha2023_test")
collection = db.get_collection("people")

with mongo_client.start_session() as session:
    db.drop_collection("people", session=session)
    mongo_client.drop_database("rinha2023_test", session=session)
    collection.create_index(
        keys=[("id")],
        unique=True,
        name="id_unique",
        session=session,
    )
    collection.create_index(
        keys=[("nickname")],
        unique=True,
        name="nickname_unique",
        session=session,
    )

mongo_client.close()
