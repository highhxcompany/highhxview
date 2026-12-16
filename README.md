# CodeVis AI — Algorithm Visualizer

A full-stack algorithm visualization platform. Paste code → watch it execute step-by-step with beautiful animations.

**No AI APIs. No paid services. Fully local and free.**

---

## Tech Stack

| Layer | Tech |
|---|---|
| Frontend | Next.js 14 (App Router), TypeScript, Tailwind CSS, Framer Motion, Monaco Editor, Zustand |
| Backend | FastAPI (Python), pure rule-based AST engine |
| Visualization | Custom animated components (ArrayViz, StackViz, VariablesPanel) |
| Video (stub) | Remotion-ready architecture |

---

## Project Structure

```
codevis-ai/
├── backend/
│   ├── main.py                    # FastAPI app entry
│   ├── requirements.txt
│   ├── routers/
│   │   ├── parse.py               # POST /api/parse-code
│   │   ├── steps.py               # POST /api/generate-steps
│   │   ├── projects.py            # CRUD /api/projects
│   │   └── video.py               # POST /api/generate-video (stub)
│   └── services/
│       └── execution_engine.py    # Rule-based step generator
└── frontend/
    └── src/
        ├── app/
        │   ├── dashboard/          # Landing / home page
        │   ├── dashboard/history/  # Saved projects
        │   └── editor/             # Code editor + visualization
        ├── components/
        │   ├── editor/CodeEditor.tsx
        │   ├── layout/Sidebar.tsx
        │   └── visualization/
        │       ├── ArrayViz.tsx
        │       ├── StackViz.tsx
        │       ├── VariablesPanel.tsx
        │       ├── VisualizationPanel.tsx
        │       └── TimelineControls.tsx
        ├── hooks/
        │   ├── usePlayback.ts
        │   └── useVisualize.ts
        ├── lib/
        │   ├── api.ts              # Backend API client
        │   ├── examples.ts         # Code snippets
        │   └── utils.ts
        └── store/visualizer.ts     # Zustand global state
```

---

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+

### 1. Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create data directory for saved projects
mkdir -p data/projects

# Start server
uvicorn main:app --reload --port 8000
```

Backend runs at: http://localhost:8000  
API docs at: http://localhost:8000/docs

### 2. Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs at: http://localhost:3000

---

## Supported Algorithms

| Algorithm | Visualization |
|---|---|
| Bubble Sort | Array bars + cell swaps |
| Selection Sort | Min-index tracking |
| Insertion Sort | Key insertion steps |
| Binary Search | Left/right/mid pointers |
| Fibonacci | Recursive call stack |
| Stack Operations | Push/pop/peek with LIFO view |
| For Loop | Variable tracking + output |

---

## API Endpoints

```
POST /api/parse-code        Detect algorithm, extract variables
POST /api/generate-steps    Generate execution step trace
POST /api/save-project      Save visualization to disk
GET  /api/projects          List all saved projects
GET  /api/load-project/{id} Load a saved project
DELETE /api/projects/{id}   Delete a project
POST /api/generate-video    Video export stub (Remotion-ready)
```

### Example: Generate Steps

```bash
curl -X POST http://localhost:8000/api/generate-steps \
  -H "Content-Type: application/json" \
  -d '{"code": "for i in range(5):\n    print(i)", "language": "python"}'
```

Response:
```json
{
  "success": true,
  "algorithm": "Loop / Iteration",
  "total_steps": 7,
  "steps": [
    {
      "step": 1,
      "line": 1,
      "line_code": "for i in range(0, 5):",
      "description": "Start loop: i from 0 to 4",
      "variables": {"i": 0, "iterations": 5},
      "array_state": [],
      "active_indices": [],
      "comparing_indices": [],
      "sorted_indices": [],
      "swap": false,
      "output": null
    }
  ]
}
```

---

## Adding More Algorithms

Edit `backend/services/execution_engine.py`:

1. Add a detection pattern in `generate_execution_steps()`
2. Write a `_your_algo_steps(code)` function
3. Return a list of step dicts using `_make_step()`

```python
def _my_algo_steps(code: str) -> list:
    steps = []
    # simulate your algorithm
    steps.append(_make_step(
        step=1, line=1,
        line_code="...",
        desc="Step description",
        explanation="Why this happens",
        variables={"n": 5},
        array=[1, 2, 3],
        active=[0], comparing=[1], sorted_idx=[],
    ))
    return steps
```

---

## Video Export (Future)

The `/api/generate-video` endpoint is a stub ready for Remotion integration.

To enable:
1. `cd frontend && npm install remotion @remotion/renderer`
2. Install FFmpeg: `sudo apt install ffmpeg`
3. Create a Remotion composition in `frontend/remotion/`
4. Call Remotion CLI from the backend video router

---

## Deployment

### Backend (Railway / Render / Fly.io)
```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port $PORT
```

### Frontend (Vercel)
```bash
npm run build
# Deploy to Vercel — set NEXT_PUBLIC_API_URL env var
```

Update `next.config.js` rewrites destination to your deployed backend URL.

---

## License

MIT — free to use, modify, and distribute.
