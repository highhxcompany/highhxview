"use client";
import { useRef } from "react";
import Editor from "@monaco-editor/react";
import { Play, Lightbulb, Download, ChevronDown } from "lucide-react";
import { useVisualizerStore } from "@/store/visualizer";
import { generateSteps, parseCode } from "@/lib/api";

const LANGUAGES = ["python", "javascript", "java", "cpp"];
const LANG_LABELS: Record<string, string> = { python: "Python", javascript: "JavaScript", java: "Java", cpp: "C++" };

export default function CodeEditor() {
  const { code, language, setCode, setLanguage, setSteps, setLoading, setError, isLoading } = useVisualizerStore();
  const editorRef = useRef<any>(null);

  async function handleVisualize() {
    if (!code.trim()) return;
    setLoading(true);
    setError(null);
    try {
      const data = await generateSteps(code, language);
      if (!data.steps || data.steps.length === 0) {
        setError("No steps generated. Try a different algorithm.");
        return;
      }
      setSteps(data.steps, data.algorithm);
    } catch (e: any) {
      const msg = e?.message || "Failed to connect to backend";
      setError(msg.includes("fetch") ? "Cannot connect to backend. Run: cd backend && uvicorn main:app --reload --port 8000" : msg);
    } finally {
      setLoading(false);
    }
  }

  async function handleAnalyze() {
    if (!code.trim()) return;
    try {
      const d = await parseCode(code, language);
      alert(`Algorithm Detected: ${d.detected_algorithm}\n\nTime Complexity: ${d.complexity_time}\nSpace Complexity: ${d.complexity_space}\n\nLoops: ${d.loops}\nFunctions: ${d.functions?.join(", ") || "none"}\nVariables: ${d.variables?.join(", ") || "none"}\nLines: ${d.lines}`);
    } catch {
      alert("Analysis failed. Make sure backend is running on port 8000.");
    }
  }

  function handleExport() {
    if (!code.trim()) return;
    const ext: Record<string, string> = { python: "py", javascript: "js", java: "java", cpp: "cpp" };
    const blob = new Blob([code], { type: "text/plain" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `codevis_${language}_${Date.now()}.${ext[language] ?? "txt"}`;
    a.click();
    URL.revokeObjectURL(a.href);
  }

  return (
    <div className="flex flex-col h-full">
      {/* Header */}
      <div className="flex items-center gap-2 px-4 py-3 border-b border-[rgba(255,255,255,0.06)] bg-[#0D1020] flex-shrink-0">
        <span className="text-[13px] font-semibold text-white">Code Editor</span>
        <div className="ml-auto relative">
          <select
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
            className="appearance-none bg-[#1A2038] border border-[rgba(255,255,255,0.1)] text-[#A8B4D0] text-[12px] pl-3 pr-7 py-1.5 rounded-lg cursor-pointer outline-none hover:border-[#6C8EFF] transition-colors"
          >
            {LANGUAGES.map((l) => <option key={l} value={l}>{LANG_LABELS[l]}</option>)}
          </select>
          <ChevronDown size={12} className="absolute right-2 top-1/2 -translate-y-1/2 text-[#6B7A99] pointer-events-none" />
        </div>
      </div>

      {/* Monaco Editor */}
      <div className="flex-1 overflow-hidden">
        <Editor
          height="100%"
          language={language === "cpp" ? "cpp" : language}
          value={code}
          onChange={(v) => setCode(v ?? "")}
          theme="vs-dark"
          onMount={(editor) => { editorRef.current = editor; }}
          options={{
            fontSize: 13,
            fontFamily: "'Geist Mono', 'JetBrains Mono', 'Fira Code', monospace",
            fontLigatures: true,
            lineHeight: 22,
            minimap: { enabled: false },
            scrollBeyondLastLine: false,
            padding: { top: 14, bottom: 14 },
            renderLineHighlight: "gutter",
            overviewRulerLanes: 0,
            scrollbar: { verticalScrollbarSize: 4, horizontalScrollbarSize: 4 },
            lineNumbersMinChars: 3,
            glyphMargin: false,
            folding: true,
            bracketPairColorization: { enabled: true },
            cursorBlinking: "smooth",
            smoothScrolling: true,
            contextmenu: false,
            wordWrap: "off",
            automaticLayout: true,
          }}
        />
      </div>

      {/* Toolbar */}
      <div className="flex items-center gap-2 px-4 py-3 border-t border-[rgba(255,255,255,0.06)] bg-[#0D1020] flex-shrink-0">
        <button
          onClick={handleVisualize}
          disabled={isLoading || !code.trim()}
          className="flex items-center gap-2 px-5 py-2 rounded-lg text-[13px] font-semibold text-white disabled:opacity-40 disabled:cursor-not-allowed transition-opacity hover:opacity-85"
          style={{ background: "linear-gradient(135deg,#6C8EFF,#A78BFA)" }}
        >
          {isLoading
            ? <div className="w-3.5 h-3.5 border-2 border-white/30 border-t-white rounded-full animate-spin" />
            : <Play size={13} fill="white" />}
          {isLoading ? "Generating…" : "Visualize"}
        </button>

        <button
          onClick={handleAnalyze}
          disabled={!code.trim()}
          className="flex items-center gap-2 px-4 py-2 rounded-lg text-[13px] font-medium text-[#A78BFA] bg-[rgba(167,139,250,0.1)] border border-[rgba(167,139,250,0.2)] hover:bg-[rgba(167,139,250,0.15)] transition-colors disabled:opacity-40"
        >
          <Lightbulb size={13} /> Analyze
        </button>

        <button
          onClick={handleExport}
          disabled={!code.trim()}
          className="flex items-center gap-2 px-4 py-2 rounded-lg text-[13px] font-medium text-[#34D399] bg-[rgba(52,211,153,0.08)] border border-[rgba(52,211,153,0.2)] hover:bg-[rgba(52,211,153,0.12)] transition-colors ml-auto disabled:opacity-40"
        >
          <Download size={13} /> Export Code
        </button>
      </div>
    </div>
  );
}
