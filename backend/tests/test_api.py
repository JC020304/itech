from fastapi.testclient import TestClient
from app.main import app
import uuid
import os

client = TestClient(app)

def test_user_isolation():
    user_a = f"user_{uuid.uuid4()}"
    user_b = f"user_{uuid.uuid4()}"
    
    # 1. User A uploads a contract
    files = {'file': ('contract_a.txt', 'This is contract A content.', 'text/plain')}
    response = client.post(
        "/api/contracts/upload",
        headers={"x-user-id": user_a},
        data={"contract_name": "Contract A"},
        files=files
    )
    assert response.status_code == 200
    
    # 2. User B tries to list contracts
    response_b = client.get("/api/contracts/list", headers={"x-user-id": user_b})
    assert response_b.status_code == 200
    assert len(response_b.json()) == 0
    
    # 3. User A lists contracts
    response_a = client.get("/api/contracts/list", headers={"x-user-id": user_a})
    assert response_a.status_code == 200
    assert len(response_a.json()) == 1
    assert response_a.json()[0]['filename'].endswith('.txt')

def test_chat_flow():
    user_id = f"user_{uuid.uuid4()}"
    
    # Send a message
    response = client.post(
        "/api/chat/message",
        headers={"x-user-id": user_id},
        json={"message": "I broke my leg playing basketball.", "history": []}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert "type" in data
    # Check if mock response logic works
    assert data["type"] == "claim_result"
    assert "missing_info" in data["data"]
