from datetime import datetime
from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, relationship
from sqlalchemy.sql import func
from typing import Optional

class Base(DeclarativeBase):
    pass

class CreatedUpdatedModel:
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        default=None,
        server_default=func.now()
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        default=None,
        server_default=func.now(),
        onupdate=func.now()
    )

class User(Base, CreatedUpdatedModel):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    chat_id: Mapped[int]