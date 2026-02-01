from datetime import date

from fastapi.testclient import TestClient


def test_shouldnt_create_person_with_long_nickname(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "x" * 33,
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 422


def test_shouldnt_create_person_with_no_string_nickname(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": 123,
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 400


def test_shouldnt_create_person_with_null_nickname(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": None,
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 400


def test_shouldnt_create_person_without_nickname(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 400
