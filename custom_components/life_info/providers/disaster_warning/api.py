"""灾害预警 API平台。"""
from __future__ import annotations

from typing import Any
from aiohttp import ClientSession

from ...api import LifeInfoError, async_request_json
from .const import CAPQUAKE_BASE, source_of


class DisasterWarningApiError(LifeInfoError):
    """灾害预警数据源返回异常."""


async def async_fetch_snapshot(session: ClientSession) -> dict[str, Any]:
    """全源快照：V3 /all 外壳，顶层 type 非源，各源 Data 可为 null."""
    payload = await async_request_json(session, "GET", f"{CAPQUAKE_BASE}/all")
    if not isinstance(payload, dict):
        raise DisasterWarningApiError("snapshot response is not a dict")
    return payload


async def async_fetch_scope(session: ClientSession, scope: str) -> Any:
    """单源最新一条 V3 外壳；503 no data yet 视为暂无数据."""
    return await async_request_json(
        session, "GET", f"{CAPQUAKE_BASE}/{source_of(scope)}"
    )
