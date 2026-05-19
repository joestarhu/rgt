from datetime import datetime

from sqlalchemy import BigInteger, DateTime, func, Boolean, false
from sqlalchemy.orm import DeclarativeBase, Mapped as M, mapped_column as mc


class ModelBase(DeclarativeBase):
    # Abstract Base Class
    __abstract__ = True

    id: M[int] = mc(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        comment="ID"
    )

    created_at: M[datetime] = mc(
        DateTime(timezone=True),
        server_default=func.now(),
        index=True,
        comment="数据创建时间"
    )

    updated_at: M[datetime] = mc(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
        index=True,
        comment="数据更新时间"
    )


class LogicDeleteMixin:
    __abstract__ = True

    is_deleted: M[bool] = mc(
        Boolean,
        server_default=false(),
        index=True,
        comment="逻辑删除标识"
    )
