from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import (
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE,
    UPLOAD_DIR,
)

from app.models.project import Project


class StorageService:

    @staticmethod
    def validate_extension(filename: str):

        suffix = Path(filename).suffix.lower()

        if suffix not in ALLOWED_EXTENSIONS:

            raise ValueError(
                f"Формат {suffix} не поддерживается."
            )

    @staticmethod
    async def save(file: UploadFile) -> Project:

        StorageService.validate_extension(file.filename)

        content = await file.read()

        if len(content) > MAX_FILE_SIZE:

            raise ValueError(
                "Размер файла превышает 50 MB."
            )

        project_id = uuid4().hex

        project_dir = UPLOAD_DIR / project_id

        project_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        suffix = Path(file.filename).suffix.lower()

        original = project_dir / f"original{suffix}"

        with open(original, "wb") as f:

            f.write(content)

        return Project(
            id=project_id,
            root=project_dir,
            original=original,
            ocr=project_dir / "ocr.json",
            objects=project_dir / "objects.json",
            layout=project_dir / "layout.json",
            result=project_dir / "result.pptx",
        )

