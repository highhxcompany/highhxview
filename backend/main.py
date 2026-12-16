from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import parse, steps, projects

app = FastAPI(title="CodeVis AI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(parse.router, prefix="/api")
app.include_router(steps.router, prefix="/api")
app.include_router(projects.router, prefix="/api")

@app.get("/")
def root():
    return {"status": "CodeVis AI running", "version": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "ok"}
