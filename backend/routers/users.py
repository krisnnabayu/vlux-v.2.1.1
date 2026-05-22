from fastapi import APIRouter, Depends, Query
from typing import List, Optional

from utils import get_current_user
from models import UserResponse, UserCreate, UserUpdateAdmin, AdminResetPasswordRequest
from services import user_service

router = APIRouter()

@router.post("/users/create", response_model=UserResponse)
async def create_user_direct(user_data: UserCreate, current_user: dict = Depends(get_current_user)):
    return await user_service.create_user_direct(user_data, current_user)

@router.delete("/users/{user_id}")
async def delete_user(user_id: str, current_user: dict = Depends(get_current_user)):
    return await user_service.delete_user(user_id, current_user)

@router.put("/users/{user_id}")
async def update_user_admin(user_id: str, update_data: UserUpdateAdmin, current_user: dict = Depends(get_current_user)):
    return await user_service.update_user_admin(user_id, update_data, current_user)

@router.post("/users/{user_id}/reset-password")
async def admin_reset_password(user_id: str, payload: AdminResetPasswordRequest, current_user: dict = Depends(get_current_user)):
    return await user_service.admin_reset_password(user_id, payload, current_user)

@router.get("/users/access-logs")
async def get_access_logs(
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=200),
    current_user: dict = Depends(get_current_user)
):
    return await user_service.fetch_access_logs(page, limit, current_user)

@router.get("/users", response_model=List[UserResponse])
async def get_users(
    is_project_leader: Optional[bool] = Query(None),
    current_user: dict = Depends(get_current_user)
):
    return await user_service.fetch_users(is_project_leader, current_user)

@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user_detail(user_id: str, current_user: dict = Depends(get_current_user)):
    return await user_service.fetch_user_by_id(user_id)

@router.get("/users/by-division/{division}", response_model=List[UserResponse])
async def get_users_by_division(division: str, current_user: dict = Depends(get_current_user)):
    return await user_service.fetch_users_by_division(division)
