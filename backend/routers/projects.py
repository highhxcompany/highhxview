import json
import uuid
import os
from datetime import datetime
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()
PROJECTS_DIR = "./data/projects"
os.makedirs(PROJECTS_DIR, exist_ok=True)


class SaveProjectRequest(BaseModel):
    name: str
    code: str
    language: str
    algorithm: str
    steps: list
    thumbnail: Optional[str] = None


@router.post("/save-project")
def save_project(req: SaveProjectRequest):
    pid = str(uuid.uuid4())
    project = {
        "id": pid,
        "name": req.name,
        "code": req.code,
        "language": req.language,
        "algorithm": req.algorithm,
        "steps": req.steps,
        "created_at": datetime.utcnow().isoformat(),
        "thumbnail": req.thumbnail,
    }
    with open(os.path.join(PROJECTS_DIR, f"{pid}.json"), "w") as f:
        json.dump(project, f, indent=2)
    return {"success": True, "id": pid}


@router.get("/load-project/{pid}")
def load_project(pid: str):
    path = os.path.join(PROJECTS_DIR, f"{pid}.json")
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Project not found")
    with open(path) as f:
        return json.load(f)


@router.get("/projects")
def list_projects():
    projects = []
    for fname in os.listdir(PROJECTS_DIR):
        if fname.endswith(".json"):
            with open(os.path.join(PROJECTS_DIR, fname)) as f:
                p = json.load(f)
            projects.append({
                "id": p["id"],
                "name": p["name"],
                "language": p["language"],
                "algorithm": p["algorithm"],
                "created_at": p["created_at"],
                "steps_count": len(p.get("steps", [])),
                "code_preview": p["code"][:120],
            })
    return sorted(projects, key=lambda x: x["created_at"], reverse=True)


@router.delete("/projects/{pid}")
def delete_project(pid: str):
    path = os.path.join(PROJECTS_DIR, f"{pid}.json")
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Project not found")
    os.remove(path)
    return {"success": True}
