"""Config flow for BYD Car Panel."""

from __future__ import annotations

import logging
import re
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import selector

from .const import (
    CONF_AMAP_KEY,
    CONF_MAP_COORD,
    CONF_MAP_PANEL,
    CONF_MAP_ZOOM,
    CONF_PLATES,
    CONF_SIDEBAR_ICON,
    CONF_SIDEBAR_TITLE,
    CONF_TITLE,
    DEFAULT_AMAP_KEY,
    DEFAULT_MAP_COORD,
    DEFAULT_MAP_PANEL,
    DEFAULT_MAP_ZOOM,
    DEFAULT_SIDEBAR_ICON,
    DEFAULT_SIDEBAR_TITLE,
    DEFAULT_TITLE,
    DOMAIN,
)

_LOGGER = logging.getLogger(__name__)


def _basic_schema(defaults: dict[str, Any]) -> vol.Schema:
    """Schema for the main configuration step."""
    return vol.Schema(
        {
            vol.Required(CONF_PLATES, default=defaults.get(CONF_PLATES, "")): selector.TextSelector(
                selector.TextSelectorConfig(type=selector.TextSelectorType.TEXT)
            ),
            vol.Optional(CONF_TITLE, default=defaults.get(CONF_TITLE, DEFAULT_TITLE)): selector.TextSelector(),
            vol.Optional(CONF_AMAP_KEY, default=defaults.get(CONF_AMAP_KEY, DEFAULT_AMAP_KEY)): selector.TextSelector(),
            vol.Optional(
                CONF_SIDEBAR_TITLE, default=defaults.get(CONF_SIDEBAR_TITLE, DEFAULT_SIDEBAR_TITLE)
            ): selector.TextSelector(),
        }
    )


def _advanced_schema(defaults: dict[str, Any]) -> vol.Schema:
    """Schema for advanced options."""
    return vol.Schema(
        {
            vol.Optional(CONF_SIDEBAR_ICON, default=defaults.get(CONF_SIDEBAR_ICON, DEFAULT_SIDEBAR_ICON)): selector.TextSelector(),
            vol.Optional(CONF_MAP_ZOOM, default=defaults.get(CONF_MAP_ZOOM, DEFAULT_MAP_ZOOM)): vol.Coerce(int),
            vol.Optional(CONF_MAP_COORD, default=defaults.get(CONF_MAP_COORD, DEFAULT_MAP_COORD)): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=["wgs84", "gcj02"],
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
            vol.Optional(CONF_MAP_PANEL, default=defaults.get(CONF_MAP_PANEL, DEFAULT_MAP_PANEL)): selector.TextSelector(),
        }
    )


class BYDCarConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for BYD Car Panel."""

    VERSION = 1

    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """First step: plates, title, AMap key, sidebar name."""
        errors: dict[str, str] = {}
        # 单例：整个集成只对应一个侧边栏面板，避免重复添加互相覆盖
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        if user_input is not None:
            plates = str(user_input.get(CONF_PLATES, "") or "")
            # 兼容逗号/中文逗号/分号/中文分号/顿号/空白分隔多个车牌
            parts = [p.strip() for p in re.split(r"[,，;；、\s]+", plates) if p.strip()]
            if not parts:
                errors[CONF_PLATES] = "plates_required"
            else:
                # 规范化为英文逗号连接，供前端统一拆分
                user_input[CONF_PLATES] = ",".join(parts)
                self._data.update(user_input)
                return await self.async_step_advanced()

        return self.async_show_form(
            step_id="user",
            data_schema=_basic_schema(self._data),
            errors=errors,
        )

    async def async_step_advanced(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Second step: advanced map / icon options."""
        if user_input is not None:
            self._data.update(user_input)
            title = self._data.get(CONF_SIDEBAR_TITLE) or DEFAULT_SIDEBAR_TITLE
            return self.async_create_entry(title=title, data=self._data)

        return self.async_show_form(
            step_id="advanced",
            data_schema=_advanced_schema(self._data),
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: config_entries.ConfigEntry):
        """Return the options flow."""
        return BYDCarOptionsFlow(config_entry)


class BYDCarOptionsFlow(config_entries.OptionsFlow):
    """Allow editing configuration after setup."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        self._entry = config_entry
        self._data: dict[str, Any] = {**dict(config_entry.data), **dict(config_entry.options)}

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Edit basic fields."""
        if user_input is not None:
            self._data.update(user_input)
            return await self.async_step_advanced()
        return self.async_show_form(step_id="init", data_schema=_basic_schema(self._data))

    async def async_step_advanced(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Edit advanced fields."""
        if user_input is not None:
            self._data.update(user_input)
            return self.async_create_entry(title="", data=self._data)
        return self.async_show_form(step_id="advanced", data_schema=_advanced_schema(self._data))
