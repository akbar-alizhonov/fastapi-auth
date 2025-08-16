from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.base import Base
from src.enums.role import RoleEnum


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"comment": "Пользователи"}

    last_name: Mapped[str] = mapped_column(nullable=False, comment="Фамилия")
    first_name: Mapped[str] = mapped_column(nullable=False, comment="Имя")
    surname: Mapped[str] = mapped_column(nullable=True, comment="Отчество")
    email: Mapped[str] = mapped_column(nullable=False, unique=True, comment="Email", index=True)
    password: Mapped[str] = mapped_column(nullable=False, comment="Password")
    is_active: Mapped[bool] = mapped_column(nullable=False, default=True, comment="Удален пользователь или нет")
    role_id: Mapped[int] = mapped_column(ForeignKey(
        "rb_roles.id"), nullable=False, default=RoleEnum.USER, comment="Роль пользователя"
    )

    role = relationship("RbRoles")