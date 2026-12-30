from datetime import datetime
from typing import Annotated

from sqlalchemy import BigInteger, DateTime, func
from sqlalchemy.orm import Mapped as M, mapped_column as mc


DATETIME_TZ = Annotated[datetime, mc(DateTime(timezone=True))]


class BaseMixin:
    id: M[int] = mc(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        comment="ID"
    )
    created_at: M[DATETIME_TZ] = mc(
        comment="数据创建时间",
        server_default=func.now()
    )

    updated_at: M[DATETIME_TZ] = mc(
        comment="数据更新时间",
        nullable=True,
    )


class SoftDeleteMixin:
    deleted_at: M[DATETIME_TZ] = mc(
        comment="数据软删除时间",
        nullable=True,
    )
