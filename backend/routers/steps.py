from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from services.execution_engine import generate_execution_steps

router = APIRouter()


class StepsRequest(BaseModel):
    code: str
    language: str = "python"
    algorithm_type: Optional[str] = None


@router.post("/generate-steps")
def generate_steps(req: StepsRequest):
    result = generate_execution_steps(req.code, req.language, req.algorithm_type)
    return {
        "success": True,
        "algorithm": result["algorithm"],
        "total_steps": len(result["steps"]),
        "steps": result["steps"],
    }
