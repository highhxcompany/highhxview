@echo off
echo Starting CodeVis AI...

echo Starting FastAPI backend on port 8000...
cd backend
if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
pip install -r requirements.txt -q
if not exist data\projects mkdir data\projects
start /B uvicorn main:app --reload --port 8000
cd ..

echo Starting Next.js frontend on port 3000...
cd frontend
call npm install -q
start /B npm run dev
cd ..

echo.
echo CodeVis AI is running!
echo   Frontend -^> http://localhost:3000
echo   Backend  -^> http://localhost:8000
echo   API Docs -^> http://localhost:8000/docs
echo.
pause
