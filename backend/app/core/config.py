from pathlib import Path

# Корень backend
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Папки проекта
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"
STATIC_DIR = BASE_DIR / "app" / "static"
TEMPLATE_DIR = BASE_DIR / "app" / "templates"

# Создаем папки автоматически
for directory in (
    UPLOAD_DIR,
    OUTPUT_DIR,
    LOG_DIR,
):
    directory.mkdir(parents=True, exist_ok=True)

# Ограничения
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

ALLOWED_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".pdf",
}

# Название приложения
APP_NAME = "PPT AI"

VERSION = "0.1.0"
