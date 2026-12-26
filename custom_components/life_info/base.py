"""生活信息 公共契约：实体描述器。"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable
from homeassistant.components.sensor import SensorEntityDescription


@dataclass(frozen=True, kw_only=True)
class LifeInfoSensorEntityDescription(SensorEntityDescription):
    """传感器描述器：value_fn 取值，attr_fn 补属性."""
    value_fn: Callable[[dict[str, Any]], Any]
    attr_fn: Callable[[dict[str, Any]], dict[str, Any]] | None = None
