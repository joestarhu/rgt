from datetime import datetime
from typing import Annotated

from sqlalchemy import BigInteger, DateTime, func, Boolean, false
from sqlalchemy.orm import Mapped as M, mapped_column as mc


DATETIME_TZ = Annotated[
    datetime,
    mc(DateTime(timezone=True), server_default=func.now(), index=True)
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
    is_deleted: M[bool] = mc(
        Boolean,
        server_default=false(),
        index=True,
        comment="软删除标识"
    )
