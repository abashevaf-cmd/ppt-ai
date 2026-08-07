from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.storage import StorageService

router = APIRouter(
    prefix="/api",
    tags=["upload"],
)


@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    try:
        project = await StorageService.save(file)

        return {
            "success": True,
            "project_id": project.id,
            "original": str(project.original),
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )
