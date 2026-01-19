from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid

router = APIRouter()

class LoginRequest(BaseModel):
    code: str

class LoginResponse(BaseModel):
    user_id: str
    token: str

@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest):
    # Mock WeChat Login
    # In production, this would call WeChat API to get openid
    # For now, we generate a deterministic user_id based on code or random if code is 'new'
    if request.code == "mock_code":
        user_id = "user_123456"
    else:
        user_id = str(uuid.uuid4())
    
    return {"user_id": user_id, "token": "mock_token_" + user_id}
