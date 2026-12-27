from datetime import datetime
from typing import Annotated

from sqlalchemy import BigInteger, DateTime, func
from sqlalchemy.orm import Mapped as M, mapped_column as mc


DATETIME_TZ = Annotated[
    datetime,
    mc(DateTime(timezone=True), server_default=func.now())
]


class BaseMixin:
    id: M[int] = mc(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        comment="ID"
    )

    created_at: M[DATETIME_TZ] = mc(comment="数据创建时间")
    updated_at: M[DATETIME_TZ] = mc(onupdate=func.now(), comment="数据更新时间")


class SoftDeleteMixin:
    deleted_at: M[datetime] = mc(
        DateTime(timezone=True),
        nullable=True,
        comment="软删除时间"
    )
