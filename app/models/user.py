from datetime import datetime

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    __tablename__ = "users"
    __table_args__ = {"schema": "devflow_db"}

    id: int | None = Field(
        default=None,
        primary_key=True
    )

    name: str

    email: str = Field(
        unique=True,
        index=True
    )

    password: str

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )