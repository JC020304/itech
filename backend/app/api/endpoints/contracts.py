from fastapi import APIRouter, UploadFile, File, Form, Header, HTTPException, Depends, BackgroundTasks
from typing import List, Optional
import shutil
import os
import uuid
from app.core.config import settings
from app.services.vector_store import add_contract_to_vector_db

router = APIRouter()

# Ensure upload directory exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_contract(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    contract_name: str = Form(...),
    x_user_id: Optional[str] = Header(None)
):
    if not x_user_id:
        raise HTTPException(status_code=401, detail="User ID required")
    
    # User Isolation: storage/uploads/{user_id}/
    user_dir = os.path.join(settings.UPLOAD_DIR, x_user_id)
    os.makedirs(user_dir, exist_ok=True)
    
    file_id = str(uuid.uuid4())
    file_extension = os.path.splitext(file.filename)[1]
    saved_filename = f"{file_id}{file_extension}"
    file_path = os.path.join(user_dir, saved_filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Trigger Async Task for OCR and Vectorization
    background_tasks.add_task(add_contract_to_vector_db, user_id=x_user_id, file_path=file_path, contract_name=contract_name)
    
    return {"id": file_id, "name": contract_name, "status": "processing"}

@router.get("/list")
def list_contracts(x_user_id: Optional[str] = Header(None)):
    if not x_user_id:
        raise HTTPException(status_code=401, detail="User ID required")
    
    user_dir = os.path.join(settings.UPLOAD_DIR, x_user_id)
    if not os.path.exists(user_dir):
        return []
    
    # This is a simple file list. In real app, query DB.
    files = []
    for f in os.listdir(user_dir):
        files.append({"filename": f})
        
    return files
