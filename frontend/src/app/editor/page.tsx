"use client";
import { useState } from "react";
import { motion } from "framer-motion";
import { Save, Info, ChevronDown } from "lucide-react";
import dynamic from "next/dynamic";
import VisualizationPanel from "@/components/visualization/VisualizationPanel";
import { useVisualizerStore } from "@/store/visualizer";
import { saveProject } from "@/lib/api";
import { CATEGORIES, EXAMPLES } from "@/lib/examples";

const CodeEditor = dynamic(() => import("@/components/editor/CodeEditor"), {
  ssr: false,
  loading: () => (
    <div className="flex-1 flex flex-col h-full">
      <div className="flex items-center gap-2 px-4 py-3 border-b border-[rgba(255,255,255,0.06)] bg-[#0D1020]">
        <span className="text-[13px] font-semibold text-white">Code Editor</span>
      </div>
      <div className="flex-1 flex items-center justify-center bg-[#080B14]">
        <div className="flex flex-col items-center gap-3">
          <div className="w-6 h-6 border-2 border-[rgba(255,255,255,0.1)] border-t-[#6C8EFF] rounded-full animate-spin" />
          <p className="text-[12px] text-[#6B7A99]">Loading editor…</p>
        </div>
      </div>
    </div>
  ),
});

const TOP_CATS = ["Sorting", "Search", "Recursion", "Two Pointer", "Stack", "Graph", "DP"];

export default function EditorPage() {
  const { code, language, algorithm, steps, setCode, setLanguage } = useVisualizerStore();
  const [saving, setSaving] = useState(false);
  const [saved, setSaved] = useState(false);
  const [openCat, setOpenCat] = useState<string | null>(null);

  async function handleSave() {
    if (!code.trim() || steps.length === 0) {
      alert("Visualize some code first, then save.");
      return;
    }
    setSaving(true);
    try {
      await saveProject({
        name: algorithm || `Project — ${new Date().toLocaleTimeString()}`,
        code, language, algorithm, steps,
      });
      setSaved(true);
      setTimeout(() => setSaved(false), 2500);
    } catch {
      alert("Save failed. Make sure backend is running on port 8000.");
    } finally {
      setSaving(false);
    }
  }

  function loadExample(ex: (typeof EXAMPLES)[0]) {
    setCode(ex.code);
    setLanguage(ex.language);
    setOpenCat(null);
  }

  return (
    <div className="flex flex-col h-full">
      {/* Top bar with category menus */}
      <div className="flex items-center gap-1 px-3 py-2 border-b border-[rgba(255,255,255,0.06)] bg-[#080B14] flex-shrink-0 overflow-x-auto">
        <div className="flex gap-0.5 flex-shrink-0">
          {TOP_CATS.map(cat => {
            const catEx = EXAMPLES.filter(e => e.category === cat);
            if (catEx.length === 0) return null;
            const isOpen = openCat === cat;
            return (
              <div key={cat} className="relative">
                <button
                  onClick={() => setOpenCat(isOpen ? null : cat)}
                  className={`flex items-center gap-1 px-2.5 py-1.5 rounded-lg text-[11px] font-medium transition-all whitespace-nowrap ${
                    isOpen ? "bg-[#1F2640] text-[#6C8EFF] border border-[rgba(108,142,255,0.3)]"
                           : "text-[#6B7A99] hover:text-[#A8B4D0] hover:bg-[#1A2038]"
                  }`}
                >
                  {cat} <ChevronDown size={9} className={`transition-transform ${isOpen ? "rotate-180" : ""}`} />
                </button>
                {isOpen && (
                  <div className="absolute top-full left-0 mt-1 bg-[#0D1020] border border-[rgba(255,255,255,0.12)] rounded-xl shadow-2xl z-50 min-w-[170px] py-1 max-h-64 overflow-y-auto">
                    {catEx.map(ex => (
                      <button key={ex.id} onClick={() => loadExample(ex)}
                        className="w-full text-left px-3 py-2 text-[12px] text-[#A8B4D0] hover:bg-[#1A2038] hover:text-white transition-colors flex items-center gap-2">
                        <span className="w-1.5 h-1.5 rounded-full bg-[#6C8EFF] opacity-60 flex-shrink-0" />
                        {ex.name}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            );
          })}
        </div>

        <div className="ml-auto flex items-center gap-2 flex-shrink-0">
          {saved && (
            <motion.span initial={{ opacity: 0, scale: 0.9 }} animate={{ opacity: 1, scale: 1 }}
              className="text-[12px] text-[#34D399] flex items-center gap-1 font-medium">
              ✓ Saved
            </motion.span>
          )}
          <button onClick={handleSave} disabled={saving || steps.length === 0}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-[12px] font-medium text-[#A8B4D0] bg-[#1A2038] border border-[rgba(255,255,255,0.08)] hover:border-[rgba(255,255,255,0.18)] hover:text-white transition-all disabled:opacity-40 disabled:cursor-not-allowed">
            <Save size={12} /> {saving ? "Saving…" : "Save"}
          </button>
          <div className="hidden md:flex items-center gap-1 px-2 py-1.5 rounded-lg text-[11px] text-[#6B7A99] bg-[#1A2038] border border-[rgba(255,255,255,0.06)]">
            <Info size={10} /> 88 algorithms · no AI APIs
          </div>
        </div>
      </div>

      {/* Split: editor left, viz right */}
      <div className="flex flex-1 overflow-hidden">
        <div className="w-1/2 border-r border-[rgba(255,255,255,0.06)] flex flex-col overflow-hidden" onClick={() => setOpenCat(null)}>
          <CodeEditor />
        </div>
        <div className="w-1/2 flex flex-col overflow-hidden" onClick={() => setOpenCat(null)}>
          <VisualizationPanel />
        </div>
      </div>
    </div>
  );
}
