from fastapi import APIRouter
from src.apis.schemes.Users import User

router = APIRouter()

@router.get("/{id}", response_model=User)
async def auth(id: int) -> dict:
    user = User(
        id=id,
        login="123",
        password="123"
    )
    return user.dict()

@router.post("/auth/login", response_model=bool)
async def auth(user: User) -> bool:
    pass

@router.post("/auth/logout", response_model=bool)
async def auth_logout(user: User) -> bool:
    pass

@router.put("/update/{id}", response_model=bool)
async def update_user(id: int, login: str, password: str) -> bool:
    pass

@router.delete("/delete/{id}", response_model=bool)
async def delete_user(id: int) -> bool:
    pass
