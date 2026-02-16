"""Файл с настройками приложения."""

# Настройки приложения
APP_NAME = "HEIC → JPG Конвертер"
APP_VERSION = "1.0.0"
SUPPORTED_EXTENSIONS = ['.heic', '.HEIC']
OUTPUT_FOLDER_NAME = "HEIC_to_JPG"
DEFAULT_JPG_QUALITY = 95

# Настройки GUI
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 180
WINDOW_RESIZABLE = False

# Тексты интерфейса
GUI_TITLES = {
    "main_window": APP_NAME,
    "select_folder_dialog": "Выберите папку с HEIC-файлами",
    "success_message_title": "Готово",
    "error_message_title": "Ошибка"
}

GUI_LABELS = {
    "main_label": "Конвертер HEIC → JPG\n(сохраняет EXIF, дату, геолокацию)",
    "button_select_folder": "Выбрать папку",
    "footer": "© 2025 | Для Windows/macOS/Linux"
}

# Настройки логирования
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Параметры сохранения изображений
IMAGE_SAVE_PARAMS = {
    "quality": DEFAULT_JPG_QUALITY,
    "subsampling": 0
}