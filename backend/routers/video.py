"""
Video export router.
Architecture is Remotion-ready. To enable actual MP4 export:
  1. npm install remotion @remotion/renderer in frontend
  2. Install ffmpeg: sudo apt install ffmpeg
  3. Replace the stub below with subprocess calls to Remotion CLI.
"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()


class VideoRequest(BaseModel):
    project_id: Optional[str] = None
    steps: Optional[list] = None
    format: str = "landscape"   # landscape | vertical
    fps: int = 30
    quality: str = "high"


@router.post("/generate-video")
def generate_video(req: VideoRequest):
    """
    Stub endpoint. In production:
    1. Serialize steps to a Remotion composition props JSON
    2. Run: npx remotion render MyComp out.mp4 --props=props.json
    3. Stream the file back or return a download URL
    """
    return {
        "success": False,
        "message": "Video export requires Remotion + FFmpeg. See docs/VIDEO_EXPORT.md for setup.",
        "steps_received": len(req.steps) if req.steps else 0,
        "format": req.format,
    }


@router.get("/video-status/{job_id}")
def video_status(job_id: str):
    return {"job_id": job_id, "status": "pending", "progress": 0}
