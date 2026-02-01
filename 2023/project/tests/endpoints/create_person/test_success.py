from datetime import date

from fastapi.testclient import TestClient


def test_should_create_person_with_long_nickname(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "a" * 32,
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
        },
    )
    assert response.status_code == 201


def test_should_create_person_with_long_name(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson1",
            "nome": "-" * 100,
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 201


def test_should_create_person_without_stack(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson2",
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 201


def test_should_create_person_with_empty_stack(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson3",
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
            "stack": [],
        },
    )

    assert response.status_code == 201


def test_should_create_person_with_long_stack(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson4",
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
            "stack": ["-" * 32],
        },
    )

    assert response.status_code == 201


def test_should_create_person_with_null_stack(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson5",
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
            "stack": None,
        },
    )

    assert response.status_code == 201
