from fastapi import APIRouter
from .users import router as users

routers = APIRouter()

routers.include_router(users)