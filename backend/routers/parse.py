import ast
import re
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()


class ParseRequest(BaseModel):
    code: str
    language: str = "python"


class ParseResponse(BaseModel):
    success: bool
    detected_algorithm: str
    complexity_time: str
    complexity_space: str
    variables: list
    loops: int
    functions: list
    lines: int
    error: Optional[str] = None


def detect_algorithm(code: str):
    c = code.lower()
    if re.search(r"arr\[j\].*arr\[j\s*\+\s*1\]", c) or "bubble" in c:
        return "Bubble Sort", "O(n²)", "O(1)"
    if re.search(r"mid\s*=.*left.*right", c) or "binary_search" in c:
        return "Binary Search", "O(log n)", "O(1)"
    if "merge" in c and "sort" in c:
        return "Merge Sort", "O(n log n)", "O(n)"
    if "quick" in c and "pivot" in c:
        return "Quick Sort", "O(n log n)", "O(log n)"
    if re.search(r"fib\w*\(n\s*-\s*1\)", c) or "fibonacci" in c:
        return "Fibonacci", "O(2ⁿ)", "O(n)"
    if "stack" in c and ("push" in c or "pop" in c):
        return "Stack Operations", "O(1)", "O(n)"
    if re.search(r"queue|deque", c) and "append" in c:
        return "Queue / BFS", "O(V+E)", "O(V)"
    if "selection" in c and "sort" in c:
        return "Selection Sort", "O(n²)", "O(1)"
    if "insertion" in c and "sort" in c:
        return "Insertion Sort", "O(n²)", "O(1)"
    if "for" in c or "while" in c:
        return "Loop / Iteration", "O(n)", "O(1)"
    return "General Code", "O(n)", "O(1)"


@router.post("/parse-code", response_model=ParseResponse)
def parse_code(req: ParseRequest):
    algo, tc, sc = detect_algorithm(req.code)
    lines = len(req.code.strip().splitlines())

    if req.language.lower() != "python":
        return ParseResponse(
            success=True,
            detected_algorithm=algo,
            complexity_time=tc,
            complexity_space=sc,
            variables=[],
            loops=req.code.lower().count("for") + req.code.lower().count("while"),
            functions=[],
            lines=lines,
        )

    try:
        tree = ast.parse(req.code)
    except SyntaxError as e:
        raise HTTPException(status_code=400, detail=f"Syntax error: {e}")

    variables = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id not in variables:
                    variables.append(t.id)
        elif isinstance(node, ast.For):
            if isinstance(node.target, ast.Name) and node.target.id not in variables:
                variables.append(node.target.id)

    loops = sum(1 for n in ast.walk(tree) if isinstance(n, (ast.For, ast.While)))
    functions = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]

    return ParseResponse(
        success=True,
        detected_algorithm=algo,
        complexity_time=tc,
        complexity_space=sc,
        variables=variables,
        loops=loops,
        functions=functions,
        lines=lines,
    )
