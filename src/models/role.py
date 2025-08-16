from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.base import Base


class RbRoles(Base):
    __tablename__ = 'rb_roles'
    __table_args__ = {"comment": "Справочник ролей"}

    name: Mapped[str] = mapped_column(nullable=False, unique=True, comment="Название роли")
    description: Mapped[str] = mapped_column(nullable=False, comment="Описание роли")


class RbBusinessElements(Base):
    __tablename__ = 'rb_business_elements'
    __table_args__ = {"comment": "Справочник бизнес элементов приложения"}

    name: Mapped[str] = mapped_column(nullable=False, unique=True, comment="Название элемента")
    description: Mapped[str] = mapped_column(nullable=False, comment="Описание элемента")


class AccessRolesRulesSettings(Base):
    __tablename__ = 'access_roles_rules_settings'
    __table_args__ = {"comment": "Настройка прав пользователя"}

    role_id: Mapped[int] = mapped_column(ForeignKey("rb_roles.id"), nullable=False, comment="Роль")
    element_id: Mapped[int] = mapped_column(ForeignKey("rb_business_elements.id"), nullable=False, comment="Элемент")

    read_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Читать только свое")
    read_all_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Читать у всех")
    create_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Создавать")
    update_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Обновлять у себя")
    update_all_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Обновлять у всех")
    delete_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Удалять только свое")
    delete_all_permission: Mapped[bool] = mapped_column(nullable=False, default=False, comment="Удалять у всех")

    role = relationship("RbRoles")
    element = relationship("RbBusinessElements")


