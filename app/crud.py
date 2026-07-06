from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.models import UserCreate, UserRead, UserUpdate # Убрал UserBase, он тут не нужен
from app.db_models import User
from app.dependency import DataBase

crud_router = APIRouter(prefix="/crud", tags=['crud'])

# --- CREATE ---
@crud_router.post("/create", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(user_in: UserCreate, db: DataBase):
    # Забираем имя из провалидированной схемы
    new_user = User(name=user_in.name) 
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user) 
    
    return new_user


# --- READ ALL (Ставим ВЫШЕ, чем поиск по ID) ---
@crud_router.get("/read/all", response_model=list[UserRead])
async def read_all_users_endpoint(db: DataBase):
    stmt = select(User)
    result = await db.execute(stmt)
    users = list(result.scalars().all())
    
    return users


# --- READ ONE ---
@crud_router.get("/read/{user_id}", response_model=UserRead)
async def read_user(user_id: int, db: DataBase):
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Пользователь не найден"
        )
        
    return user