from datetime import datetime

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    __abstract__ = True

    id: Mapped[int] = mapped_column(primary_key=True, comment="Идентификатор записи")
    created_at: Mapped[datetime] = mapped_column(
        default=datetime.now,
        server_default="now()",
        comment="Дата и время создания записи"
    )
    modified_at: Mapped[datetime] = mapped_column(
        default=datetime.now,
        server_default="now()",
        onupdate=datetime.now,
        comment="Дата и время обновления записи"
    )
