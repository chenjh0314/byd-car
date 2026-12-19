"""Constants for the BYD Car Panel integration."""

DOMAIN = "byd_car"

# Config flow keys
CONF_PLATES = "plates"          # 车牌号，多个用英文逗号分隔
CONF_TITLE = "title"            # 面板标题
CONF_AMAP_KEY = "amap_key"      # 高德 Web服务 Key（可选，静态地图用）
CONF_AMAP_JS_KEY = "amap_js_key"      # 高德 Web端 JS API Key（可选，交互地图用）
CONF_AMAP_JS_SECRET = "amap_js_secret"  # 高德 JS API 安全密钥 jscode（2.0 必填）
CONF_MAP_ZOOM = "map_zoom"      # 静态地图缩放
CONF_SIDEBAR_TITLE = "sidebar_title"  # 侧边栏显示名
CONF_SIDEBAR_ICON = "sidebar_icon"    # 侧边栏图标

DEFAULT_TITLE = "我的车"
DEFAULT_SIDEBAR_TITLE = "BYD 车辆"
DEFAULT_SIDEBAR_ICON = "mdi:car-electric"
DEFAULT_AMAP_KEY = ""
DEFAULT_AMAP_JS_KEY = ""
DEFAULT_AMAP_JS_SECRET = ""
DEFAULT_MAP_ZOOM = 15

# Panel / frontend resources
PANEL_URL_PATH = "byd-car"               # 侧边栏入口 URL（/byd-car）
PANEL_WEBCOMPONENT = "byd-car-panel"     # 自定义元素名
PANEL_JS_PATH = "/byd_car/panel/byd-car-panel.js"  # 静态资源 URL
PANEL_JS_FILE = "panel/byd-car-panel.js"           # 相对集成目录的文件路径
