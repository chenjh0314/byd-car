"""The BYD Car Panel integration.

Registers a sidebar panel that renders a full-screen BYD dashboard.
All vehicle data is read live from byd_china entities by the frontend;
this integration only carries configuration (plates / AMap key) to the panel.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path

from homeassistant.components import frontend, panel_custom
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.typing import ConfigType

from .const import (
    CONF_AMAP_KEY,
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
    PANEL_JS_FILE,
    PANEL_JS_PATH,
    PANEL_URL_PATH,
    PANEL_WEBCOMPONENT,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up the integration (no YAML configuration supported)."""
    hass.data.setdefault(DOMAIN, {})
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Register the static frontend file and the sidebar panel."""
    hass.data.setdefault(DOMAIN, {})

    # Serve the panel JS from inside the integration directory.
    js_full_path = hass.config.path("custom_components", DOMAIN, *PANEL_JS_FILE.split("/"))
    try:
        # HA 2024.4+ 推荐 API
        from homeassistant.components.http import StaticPathConfig

        await hass.http.async_register_static_paths(
            [StaticPathConfig(PANEL_JS_PATH, js_full_path, True)]
        )
    except (ImportError, AttributeError):
        # 兼容旧版本
        hass.http.register_static_path(PANEL_JS_PATH, js_full_path, True)

    await _register_panel(hass, entry)

    entry.async_on_unload(entry.add_update_listener(_async_update_listener))
    return True


def _integration_version() -> str:
    """Read the integration version from manifest.json as the single source of truth."""
    try:
        manifest = Path(__file__).with_name("manifest.json")
        return json.loads(manifest.read_text(encoding="utf-8")).get("version", "")
    except (OSError, ValueError):
        return ""


def _panel_config(entry: ConfigEntry) -> dict:
    """Build the config object passed to the frontend panel."""
    data = {**dict(entry.data), **dict(entry.options)}
    plates = str(data.get(CONF_PLATES, "") or "")
    return {
        "plate": [p.strip() for p in plates.split(",") if p.strip()],
        "title": data.get(CONF_TITLE) or DEFAULT_TITLE,
        "amap_key": data.get(CONF_AMAP_KEY) or DEFAULT_AMAP_KEY,
        "map_zoom": data.get(CONF_MAP_ZOOM) or DEFAULT_MAP_ZOOM,
        "map_coord": DEFAULT_MAP_COORD,
        "map_panel": data.get(CONF_MAP_PANEL) or DEFAULT_MAP_PANEL,
        "integration_version": _integration_version(),
    }


async def _register_panel(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Register (or re-register) the custom sidebar panel."""
    data = {**dict(entry.data), **dict(entry.options)}
    sidebar_title = data.get(CONF_SIDEBAR_TITLE) or DEFAULT_SIDEBAR_TITLE
    sidebar_icon = data.get(CONF_SIDEBAR_ICON) or DEFAULT_SIDEBAR_ICON

    await panel_custom.async_register_panel(
        hass,
        frontend_url_path=PANEL_URL_PATH,
        webcomponent_name=PANEL_WEBCOMPONENT,
        sidebar_title=sidebar_title,
        sidebar_icon=sidebar_icon,
        module_url=f"{PANEL_JS_PATH}?v=1.0.9",
        config=_panel_config(entry),
        require_admin=False,
    )
    _LOGGER.info("BYD Car Panel registered at /%s", PANEL_URL_PATH)


async def _async_update_listener(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Re-register the panel when options change."""
    await _register_panel(hass, entry)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Remove the panel on unload."""
    frontend.async_remove_panel(hass, PANEL_URL_PATH)
    hass.data.get(DOMAIN, {}).pop(entry.entry_id, None)
    return True
