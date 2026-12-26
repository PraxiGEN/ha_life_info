"""生活信息 协调器基类：一条目多账户，机制在基类，取数由私有包实现。"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .base import LifeInfoSensorEntityDescription
from .const import CONF_ACCOUNTS, CONF_SERVICE, DOMAIN, LOGGER


class LifeInfoCoordinator(DataUpdateCoordinator[dict[str, dict[str, Any]]]):
    """协调器基类：data 以账户 key 索引，每账户一台设备."""

    def __init__(
        self,
        hass: HomeAssistant,
        entry: LifeInfoConfigEntry,
        *,
        update_interval: timedelta,
    ) -> None:
        super().__init__(
            hass,
            LOGGER,
            name=f"{DOMAIN}_{entry.entry_id}",
            config_entry=entry,
            update_interval=update_interval,
        )
        self.entry = entry

    @property
    def service_id(self) -> str:
        """服务标识：条目级唯一 ID，也是实体 unique_id 前缀."""
        return str(self.entry.data[CONF_SERVICE])

    @property
    def accounts(self) -> list[dict[str, Any]]:
        """账户清单：options 可变层，增删账户后重载生效."""
        return list(self.entry.options.get(CONF_ACCOUNTS, []))

    async def _async_update_data(self) -> dict[str, dict[str, Any]]:
        """刷新入口：异常翻译由私有 _async_fetch 完成，基类只透传."""
        return await self._async_fetch()

    async def _async_fetch(self) -> dict[str, dict[str, Any]]:
        """取数：私有包实现，返回按账户 key 索引的规范化读数."""
        raise NotImplementedError

    def account_key(self, account: dict[str, Any]) -> str:
        """账户 key：私有包实现（燃气为用户号）."""
        raise NotImplementedError

    def device_identifier(self, account: dict[str, Any]) -> tuple[str, str]:
        """设备唯一标识：条目 service_id + 账户 key，供设备与孤儿清理共用."""
        return (DOMAIN, f"{self.service_id}_{self.account_key(account)}")

    def device_info_for(self, account: dict[str, Any]) -> dr.DeviceInfo:
        """设备信息：私有包实现，每账户一台."""
        raise NotImplementedError

    def remove_stale_devices(self) -> None:
        """移除账户后清理孤儿设备，删除设备时 HA 连带删除其下实体."""
        expected = {
            self.device_identifier(account) for account in self.accounts
        }
        dev_reg = dr.async_get(self.hass)
        for device in dr.async_entries_for_config_entry(dev_reg, self.entry.entry_id):
            if expected.isdisjoint(device.identifiers):
                dev_reg.async_remove_device(device.id)


@dataclass
class LifeInfoRuntimeData:
    """条目运行时数据：每条目一个协调器 + 私有包声明的实体描述."""

    coordinator: LifeInfoCoordinator
    sensor_descriptions: tuple[LifeInfoSensorEntityDescription, ...]


type LifeInfoConfigEntry = ConfigEntry[LifeInfoRuntimeData]
