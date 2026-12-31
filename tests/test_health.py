import pytest
from fastapi.testclient import TestClient

from app.main import PLACEHOLDER_REPLY, app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_returns_placeholder():
    response = client.post("/chat", json={"message": "Where is my order?"})
    assert response.status_code == 200
    assert response.json() == {"reply": PLACEHOLDER_REPLY}


@pytest.mark.parametrize("message", ["", "   "])
def test_chat_rejects_empty_message(message):
    assert client.post("/chat", json={"message": message}).status_code == 422
