from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


# Базовая схема (общие поля)
class UserBase(BaseModel):
    name: str


# Схема для СОЗДАНИЯ (принимает только имя)
class UserCreate(UserBase):
    pass


# Схема для ОБНОВЛЕНИЯ (все поля необязательные)
class UserUpdate(BaseModel):
    name: Optional[str] = None


# Схема для ОТВЕТА (то, что улетит клиенту)
class UserRead(UserBase):
    id: int
    last_login: Optional[datetime]
    created_at: datetime

    # Разрешаем читать данные из ORM-моделей SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
