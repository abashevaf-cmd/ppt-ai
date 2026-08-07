from dataclasses import dataclass
from pathlib import Path


@dataclass
class Project:

    id: str

    root: Path

    original: Path

    ocr: Path

    objects: Path

    layout: Path

    result: Path

