from datetime import date

from fastapi.testclient import TestClient


def test_shouldnt_create_person_with_long_stack(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson",
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
            "stack": ["-" * 33],
        },
    )

    assert response.status_code == 422


def test_shouldnt_create_person_with_no_string_stack(client: TestClient):
    response = client.post(
        "/pessoas",
        json={
            "apelido": "testperson",
            "nome": "Test Person",
            "nascimento": date.today().isoformat(),
            "stack": [123],
        },
    )

    assert response.status_code == 400
