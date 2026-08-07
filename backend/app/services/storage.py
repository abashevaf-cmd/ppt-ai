from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import (
    UPLOAD_DIR,
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE,
)


class StorageService:
    """
    Сервис сохранения файлов.
    """

    @staticmethod
    def validate_extension(filename: str) -> None:
        suffix = Path(filename).suffix.lower()

        if suffix not in ALLOWED_EXTENSIONS:
            raise ValueError(
                f"Формат {suffix} не поддерживается."
            )

    @staticmethod
    async def save(file: UploadFile) -> Path:

        StorageService.validate_extension(file.filename)

        data = await file.read()

        if len(data) > MAX_FILE_SIZE:
            raise ValueError(
                "Размер файла превышает 50 MB."
            )

        filename = f"{uuid4().hex}{Path(file.filename).suffix.lower()}"

        filepath = UPLOAD_DIR / filename

        with open(filepath, "wb") as f:
            f.write(data)

        return filepath
