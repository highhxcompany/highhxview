"use client";
import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { useRouter } from "next/navigation";
import { Clock, Trash2, Play, AlertCircle } from "lucide-react";
import { listProjects, deleteProject, loadProject } from "@/lib/api";
import { useVisualizerStore } from "@/store/visualizer";

interface Project {
  id: string; name: string; language: string; algorithm: string;
  created_at: string; steps_count: number; code_preview: string;
}

const LANG_COLORS: Record<string, string> = {
  python:"#6C8EFF", javascript:"#FBBF24", java:"#F472B6", cpp:"#34D399",
};

export default function HistoryPage() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();
  const { setCode, setLanguage, setSteps } = useVisualizerStore();

  useEffect(() => { fetchProjects(); }, []);

  async function fetchProjects() {
    try { setLoading(true); setProjects(await listProjects()); }
    catch { setError("Cannot load projects. Make sure backend is running on port 8000."); }
    finally { setLoading(false); }
  }

  async function handleLoad(id: string) {
    try {
      const data = await loadProject(id);
      setCode(data.code); setLanguage(data.language); setSteps(data.steps, data.algorithm);
      router.push("/editor");
    } catch { alert("Failed to load project."); }
  }

  async function handleDelete(id: string) {
    if (!confirm("Delete this project?")) return;
    try { await deleteProject(id); setProjects(p => p.filter(x => x.id !== id)); }
    catch { alert("Failed to delete."); }
  }

  return (
    <div className="h-full overflow-y-auto px-10 py-10">
      <div className="mb-8">
        <h1 className="text-2xl font-bold mb-1">Project History</h1>
        <p className="text-[13px] text-[#6B7A99]">Your saved visualizations — load any to continue.</p>
      </div>

      {loading && (
        <div className="flex items-center gap-3 text-[#6B7A99] text-[13px]">
          <div className="w-4 h-4 border-2 border-[rgba(255,255,255,0.1)] border-t-[#6C8EFF] rounded-full animate-spin" />
          Loading projects…
        </div>
      )}

      {error && (
        <div className="flex items-start gap-3 p-4 rounded-xl bg-[rgba(248,113,113,0.08)] border border-[rgba(248,113,113,0.25)] text-[#F87171] text-[13px] max-w-lg">
          <AlertCircle size={16} className="flex-shrink-0 mt-0.5" />{error}
        </div>
      )}

      {!loading && !error && projects.length === 0 && (
        <div className="flex flex-col items-center justify-center py-24 gap-4 text-center">
          <div className="w-14 h-14 rounded-2xl bg-[#1A2038] border border-[rgba(255,255,255,0.06)] flex items-center justify-center">
            <Clock size={22} className="text-[#6B7A99]" />
          </div>
          <p className="text-[14px] text-[#6B7A99]">No saved projects yet.</p>
          <p className="text-[12px] text-[#6B7A99] opacity-60">Visualize code in the Editor and save it here.</p>
          <button onClick={() => router.push("/editor")}
            className="mt-2 px-4 py-2 rounded-lg text-[13px] font-medium text-white"
            style={{ background:"linear-gradient(135deg,#6C8EFF,#A78BFA)" }}>
            Open Editor
          </button>
        </div>
      )}

      <div className="grid grid-cols-3 gap-4">
        {projects.map((p, i) => (
          <motion.div key={p.id} initial={{ opacity:0, y:12 }} animate={{ opacity:1, y:0 }} transition={{ delay:i*0.06 }}
            className="group p-5 rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] hover:border-[rgba(255,255,255,0.12)] transition-all">
            <div className="flex items-center gap-2 mb-3">
              <span className="text-[10px] font-semibold uppercase tracking-widest px-2 py-0.5 rounded-full"
                style={{ color:LANG_COLORS[p.language]??"#6B7A99", background:`${LANG_COLORS[p.language]??"#6B7A99"}18`, border:`1px solid ${LANG_COLORS[p.language]??"#6B7A99"}40` }}>
                {p.language}
              </span>
              <span className="text-[10px] text-[#6B7A99] ml-auto">{p.steps_count} steps</span>
            </div>
            <p className="text-[14px] font-semibold mb-1">{p.name}</p>
            <p className="text-[11px] text-[#6C8EFF] mb-3">{p.algorithm}</p>
            <div className="bg-[#080B14] rounded-lg px-3 py-2 mb-4 font-mono text-[11px] text-[#6B7A99] overflow-hidden h-12 leading-relaxed">{p.code_preview}</div>
            <p className="text-[10px] text-[#6B7A99] mb-4">
              {new Date(p.created_at).toLocaleDateString("en-US", { month:"short", day:"numeric", year:"numeric", hour:"2-digit", minute:"2-digit" })}
            </p>
            <div className="flex gap-2">
              <button onClick={() => handleLoad(p.id)}
                className="flex-1 flex items-center justify-center gap-1.5 py-2 rounded-lg text-[12px] font-medium text-white hover:opacity-85 transition-opacity"
                style={{ background:"linear-gradient(135deg,#6C8EFF,#A78BFA)" }}>
                <Play size={12} />Load
              </button>
              <button onClick={() => handleDelete(p.id)}
                className="w-9 h-9 flex items-center justify-center rounded-lg bg-[rgba(248,113,113,0.08)] border border-[rgba(248,113,113,0.2)] text-[#F87171] hover:bg-[rgba(248,113,113,0.15)] transition-colors">
                <Trash2 size={13} />
              </button>
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
