"""Constants for the BYD Car Panel integration."""

DOMAIN = "byd_car"

# Config flow keys
CONF_PLATES = "plates"          # 车牌号，多个用英文逗号分隔
CONF_TITLE = "title"            # 面板标题
CONF_AMAP_KEY = "amap_key"      # 高德 Web服务 Key（可选）
CONF_MAP_ZOOM = "map_zoom"      # 静态地图缩放
CONF_MAP_COORD = "map_coord"    # 坐标类型 wgs84/gcj02
CONF_MAP_PANEL = "map_panel"    # 墨澜地图面板路径
CONF_SIDEBAR_TITLE = "sidebar_title"  # 侧边栏显示名
CONF_SIDEBAR_ICON = "sidebar_icon"    # 侧边栏图标

DEFAULT_TITLE = "我的车"
DEFAULT_SIDEBAR_TITLE = "BYD 车辆"
DEFAULT_SIDEBAR_ICON = "mdi:car-electric"
DEFAULT_AMAP_KEY = ""
DEFAULT_MAP_ZOOM = 15
DEFAULT_MAP_COORD = "wgs84"
DEFAULT_MAP_PANEL = "/local/gaode_maps/www/index.html"

# Panel / frontend resources
PANEL_URL_PATH = "byd-car"               # 侧边栏入口 URL（/byd-car）
PANEL_WEBCOMPONENT = "byd-car-panel"     # 自定义元素名
PANEL_JS_PATH = "/byd_car/panel/byd-car-panel.js"  # 静态资源 URL
PANEL_JS_FILE = "panel/byd-car-panel.js"           # 相对集成目录的文件路径
