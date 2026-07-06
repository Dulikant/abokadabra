from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy import String, DateTime, func
from datetime import datetime
from typing import Optional


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
    __tablename__ = "users"
    name: Mapped[str] = mapped_column(String(30))
    last_login: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    
    # ВОТ ЭТО ПОЛЕ НУЖНО ДОБАВИТЬ:
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
