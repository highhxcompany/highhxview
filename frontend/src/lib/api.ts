const BASE = "/api";

async function request(url: string, opts?: RequestInit) {
  try {
    const res = await fetch(url, opts);
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`HTTP ${res.status}: ${text}`);
    }
    return res.json();
  } catch (e: any) {
    if (e.message?.includes("fetch") || e.message?.includes("Failed to fetch") || e.message?.includes("NetworkError")) {
      throw new Error("Cannot connect to backend. Run: cd backend && uvicorn main:app --reload --port 8000");
    }
    throw e;
  }
}

export async function parseCode(code: string, language: string) {
  return request(`${BASE}/parse-code`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code, language }),
  });
}

export async function generateSteps(code: string, language: string, algorithm_type?: string) {
  return request(`${BASE}/generate-steps`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code, language, algorithm_type }),
  });
}

export async function saveProject(payload: {
  name: string; code: string; language: string; algorithm: string; steps: any[];
}) {
  return request(`${BASE}/save-project`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function listProjects() {
  return request(`${BASE}/projects`);
}

export async function loadProject(id: string) {
  return request(`${BASE}/load-project/${id}`);
}

export async function deleteProject(id: string) {
  return request(`${BASE}/projects/${id}`, { method: "DELETE" });
}
