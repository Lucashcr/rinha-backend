from datetime import date

from fastapi.testclient import TestClient


def test_shouldnt_create_person_with_long_name(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson",
            "nome": "-" * 101,
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 422


def test_shouldnt_create_person_with_no_string_name(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson",
            "nome": 123,
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 400


def test_shouldnt_create_person_with_null_name(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson",
            "nome": None,
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 400


def test_shouldnt_create_person_without_name(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson",
            "nascimento": date.today().isoformat(),
        },
    )

    assert response.status_code == 400
