"use client";
import { useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Cpu, SkipBack, Play, Pause, SkipForward, RotateCcw } from "lucide-react";
import { useVisualizerStore, ExecutionStep } from "@/store/visualizer";

/* ── safe helpers ─────────────────────────────────────────────────────────── */
const safeList = (v: any): any[] => Array.isArray(v) ? v : [];
const safeStr  = (v: any): string => v == null ? "" : typeof v === "object" ? JSON.stringify(v) : String(v);
const safeInt  = (v: any, d = 0): number => { const n = Number(v); return isNaN(n) ? d : Math.floor(n); };

/* ── Timeline ─────────────────────────────────────────────────────────────── */
function Timeline() {
  const store = useVisualizerStore();
  const { steps, currentStep, isPlaying, speed } = store;
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);

  useEffect(() => {
    if (timer.current) clearInterval(timer.current);
    if (isPlaying && steps.length > 0) {
      timer.current = setInterval(() => {
        const s = useVisualizerStore.getState();
        if (s.currentStep < s.steps.length - 1) s.nextStep();
        else s.setIsPlaying(false);
      }, speed);
    }
    return () => { if (timer.current) clearInterval(timer.current); };
  }, [isPlaying, speed, steps.length]);

  if (steps.length === 0) return null;
  const pct = steps.length > 1 ? (currentStep / (steps.length - 1)) * 100 : 0;

  function scrub(e: React.MouseEvent<HTMLDivElement>) {
    const r = e.currentTarget.getBoundingClientRect();
    const idx = Math.round(((e.clientX - r.left) / r.width) * (steps.length - 1));
    store.setCurrentStep(Math.max(0, Math.min(steps.length - 1, idx)));
  }

  return (
    <div className="border-t border-[rgba(255,255,255,0.06)] bg-[#0D1020] px-4 py-3 flex-shrink-0">
      <div className="h-1.5 bg-[#1A2038] rounded-full mb-3 cursor-pointer" onClick={scrub}>
        <div className="h-full rounded-full" style={{ background:"linear-gradient(90deg,#6C8EFF,#A78BFA)", width:`${pct}%`, transition:"width 0.12s" }} />
      </div>
      <div className="flex items-center gap-2">
        <Btn onClick={store.reset}><RotateCcw size={12}/></Btn>
        <Btn onClick={store.prevStep}><SkipBack size={13}/></Btn>
        <button onClick={() => store.setIsPlaying(!isPlaying)}
          className="w-8 h-8 rounded-lg flex items-center justify-center text-white"
          style={{ background:"linear-gradient(135deg,#6C8EFF,#A78BFA)" }}>
          {isPlaying ? <Pause size={14}/> : <Play size={14}/>}
        </button>
        <Btn onClick={store.nextStep}><SkipForward size={13}/></Btn>
        <span className="text-[12px] text-[#6B7A99] font-mono ml-1">{currentStep + 1} / {steps.length}</span>
        <select value={speed} onChange={e => store.setSpeed(Number(e.target.value))}
          className="ml-auto bg-[#1A2038] border border-[rgba(255,255,255,0.08)] text-[#A8B4D0] text-[11px] px-2 py-1 rounded-lg outline-none">
          <option value={2000}>0.5×</option>
          <option value={1000}>1×</option>
          <option value={500}>2×</option>
          <option value={250}>4×</option>
        </select>
      </div>
    </div>
  );
}

function Btn({ onClick, children }: { onClick:()=>void; children:React.ReactNode }) {
  return (
    <button onClick={onClick}
      className="w-7 h-7 rounded-lg bg-[#1A2038] border border-[rgba(255,255,255,0.08)] flex items-center justify-center text-[#A8B4D0] hover:text-white hover:bg-[#1F2640] transition-all">
      {children}
    </button>
  );
}

/* ── Section label ────────────────────────────────────────────────────────── */
function SL({ label }: { label: string }) {
  return (
    <div className="flex items-center gap-2 mb-2 mt-1">
      <span className="text-[10px] font-semibold text-[#6B7A99] uppercase tracking-widest whitespace-nowrap">{label}</span>
      <div className="flex-1 h-px bg-[rgba(255,255,255,0.05)]" />
    </div>
  );
}

/* ── Array / Bar viz ──────────────────────────────────────────────────────── */
function ArrayViz({ step }: { step: ExecutionStep }) {
  const arr = safeList(step.array_state).filter((v): v is number => typeof v === "number");
  if (arr.length === 0) return null;
  const max = Math.max(...arr.map(Math.abs), 1);
  const active   = safeList(step.active_indices);
  const comparing= safeList(step.comparing_indices);
  const sorted   = safeList(step.sorted_indices);

  function cellColor(i: number) {
    if (active.includes(i))    return { bg:"#6C8EFF",   border:"#6C8EFF",   text:"#fff",    ty:-8, shadow:"0 4px 16px rgba(108,142,255,0.45)" };
    if (comparing.includes(i)) return { bg:"rgba(167,139,250,0.2)", border:"#A78BFA", text:"#A78BFA", ty:-3, shadow:"none" };
    if (sorted.includes(i))    return { bg:"rgba(52,211,153,0.15)",  border:"#34D399",  text:"#34D399",  ty:0,  shadow:"none" };
    return                            { bg:"#1A2038",   border:"rgba(255,255,255,0.1)", text:"#F0F4FF", ty:0, shadow:"none" };
  }

  return (
    <div>
      {/* Bar chart */}
      <div className="flex items-end gap-0.5 h-14 bg-[#080B14] rounded-lg px-1 py-1 mb-3">
        {arr.map((v, i) => {
          const c = cellColor(i);
          return <div key={i} className="flex-1 rounded-t-sm transition-all duration-300"
            style={{ height:`${Math.max(6,(Math.abs(v)/max)*100)}%`, background:c.bg, minWidth:4 }}/>;
        })}
      </div>
      {/* Cell boxes */}
      <div className="flex gap-1.5 flex-wrap" style={{ paddingBottom:24 }}>
        {arr.map((v, i) => {
          const c = cellColor(i);
          return (
            <div key={i} className="relative">
              <div className="w-10 h-10 rounded-xl flex items-center justify-center font-mono text-[13px] font-bold border-2 transition-all duration-200"
                style={{ background:c.bg, borderColor:c.border, color:c.text, transform:`translateY(${c.ty}px)`, boxShadow:c.shadow }}>
                {v}
              </div>
              <span className="absolute text-[9px] text-[#6B7A99] font-mono left-1/2 -translate-x-1/2" style={{ bottom:-18 }}>[{i}]</span>
            </div>
          );
        })}
      </div>
      {/* Legend */}
      <div className="flex gap-3 flex-wrap pt-1">
        {[["#6C8EFF","Active"],["#A78BFA","Comparing"],["#34D399","Sorted/Done"]].map(([c,l])=>(
          <div key={l} className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded" style={{ background:c }}/>
            <span className="text-[10px] text-[#6B7A99]">{l}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

/* ── Stack viz ────────────────────────────────────────────────────────────── */
function StackViz({ items }: { items: string[] }) {
  const safe = safeList(items);
  if (safe.length === 0)
    return <div className="text-[12px] text-[#6B7A99] text-center py-3 border border-dashed border-[rgba(255,255,255,0.08)] rounded-lg">Stack is empty</div>;
  return (
    <div className="flex flex-col gap-1 max-h-44 overflow-y-auto">
      {[...safe].reverse().map((item, idx) => {
        const isTop = idx === 0;
        return (
          <div key={`${item}-${idx}`}
            className={`flex items-center gap-2 px-3 py-2 rounded-lg border font-mono text-[12px] ${
              isTop ? "bg-[rgba(108,142,255,0.12)] border-[#6C8EFF] text-[#6C8EFF]"
                    : "bg-[#1A2038] border-[rgba(255,255,255,0.08)] text-[#A8B4D0]"}`}>
            <span className="text-[10px] text-[#6B7A99] w-4 text-right">{safe.length-1-idx}</span>
            <span className="flex-1 truncate">{safeStr(item)}</span>
            {isTop && <span className="text-[9px] bg-[#6C8EFF] text-white px-1.5 py-0.5 rounded-full font-sans">TOP</span>}
          </div>
        );
      })}
    </div>
  );
}

/* ── Call stack (recursion) ───────────────────────────────────────────────── */
function CallStack({ items }: { items: string[] }) {
  const safe = safeList(items);
  if (safe.length === 0) return null;
  return (
    <div className="flex flex-col gap-1 max-h-40 overflow-y-auto">
      {[...safe].reverse().map((call, idx) => {
        const isTop = idx === 0;
        const depth = safe.length - 1 - idx;
        return (
          <div key={`${call}-${idx}`}
            className={`flex items-center gap-2 px-3 py-1.5 rounded-lg font-mono text-[12px] border ${
              isTop ? "bg-[rgba(108,142,255,0.15)] border-[#6C8EFF] text-[#6C8EFF]"
                    : "bg-[#1A2038] border-[rgba(255,255,255,0.06)] text-[#A8B4D0]"}`}
            style={{ marginLeft:`${depth*8}px` }}>
            {isTop && <span className="text-[9px] bg-[#6C8EFF] text-white px-1 rounded font-sans flex-shrink-0">▶</span>}
            <span className="flex-1 truncate">{safeStr(call)}</span>
            <span className="text-[10px] text-[#6B7A99] flex-shrink-0">d={depth}</span>
          </div>
        );
      })}
    </div>
  );
}

/* ── Variables panel ──────────────────────────────────────────────────────── */
const SKIP_VARS = new Set(["inorder","preorder","sorted","coloring","all_dists","dists","distances","bstr","lps","heap"]);
function VarsPanel({ vars, prev }: { vars:Record<string,any>; prev:Record<string,any> }) {
  const entries = Object.entries(vars||{}).filter(([k])=>!SKIP_VARS.has(k));
  if (!entries.length) return null;
  return (
    <div className="grid gap-2" style={{ gridTemplateColumns:"repeat(auto-fill,minmax(76px,1fr))" }}>
      {entries.map(([k,v])=>{
        const changed = JSON.stringify((prev||{})[k]) !== JSON.stringify(v);
        let display = "—";
        try {
          if (v!=null) {
            if (Array.isArray(v)) display=`[${v.slice(0,3).join(",")}${v.length>3?"…":""}]`;
            else if (typeof v==="object") display=JSON.stringify(v).slice(0,14);
            else { const s=String(v); display=s.length>12?s.slice(0,11)+"…":s; }
          }
        } catch { display="?"; }
        return (
          <div key={k} className={`rounded-xl p-2.5 text-center border transition-all duration-300 ${
            changed?"bg-[rgba(108,142,255,0.12)] border-[#6C8EFF]":"bg-[#1A2038] border-[rgba(255,255,255,0.06)]"}`}>
            <p className="text-[10px] text-[#6B7A99] font-mono mb-1 truncate">{k}</p>
            <p className={`text-[13px] font-bold font-mono leading-tight break-all ${changed?"text-[#6C8EFF]":"text-white"}`}>{display}</p>
          </div>
        );
      })}
    </div>
  );
}

/* ── Tree SVG ─────────────────────────────────────────────────────────────── */
function TreeSVG({ step }: { step: ExecutionStep }) {
  const POS: Record<number,[number,number]> = {
    4:[200,34], 2:[115,94], 6:[285,94], 1:[68,154], 3:[162,154], 5:[238,154], 7:[332,154],
  };
  const EDGES: [number,number][] = [[4,2],[4,6],[2,1],[2,3],[6,5],[6,7]];
  const vars = step.variables || {};
  const activeNode = safeInt(vars.node ?? vars.root, -999);
  const stackNums  = safeList(step.stack_state).map(s=>safeInt(s,-999)).filter(n=>n!==-999);
  const outNums    = (safeStr(step.output).match(/\d+/g)||[]).map(Number);
  const visited    = new Set([...stackNums,...outNums]);

  return (
    <svg viewBox="0 0 400 200" style={{ width:"100%", height:180 }}>
      {EDGES.map(([f,t])=>{
        const fp=POS[f],tp=POS[t]; if(!fp||!tp) return null;
        const hi=f===activeNode||t===activeNode;
        return <line key={`${f}-${t}`} x1={fp[0]} y1={fp[1]} x2={tp[0]} y2={tp[1]}
          stroke={hi?"rgba(108,142,255,0.5)":"rgba(255,255,255,0.1)"} strokeWidth={hi?2.5:1.5}/>;
      })}
      {Object.entries(POS).map(([id,[cx,cy]])=>{
        const n=Number(id);
        const isActive=n===activeNode;
        const isVisited=visited.has(n)&&!isActive;
        return (
          <g key={id}>
            <circle cx={cx} cy={cy} r={isActive?22:19}
              fill={isActive?"#6C8EFF":isVisited?"rgba(52,211,153,0.85)":"#1A2038"}
              stroke={isActive?"#6C8EFF":isVisited?"#34D399":"rgba(255,255,255,0.15)"}
              strokeWidth={2} style={{ transition:"fill 0.25s,stroke 0.25s" }}/>
            <text x={cx} y={cy+5} textAnchor="middle" fill="white" fontSize={13} fontWeight="bold" fontFamily="monospace">{n}</text>
          </g>
        );
      })}
      <g>
        <circle cx={44} cy={190} r={5} fill="#6C8EFF"/>
        <text x={54} y={194} fill="#6B7A99" fontSize={10}>Current</text>
        <circle cx={120} cy={190} r={5} fill="#34D399"/>
        <text x={130} y={194} fill="#6B7A99" fontSize={10}>Visited</text>
        <circle cx={190} cy={190} r={5} fill="#1A2038" stroke="rgba(255,255,255,0.2)" strokeWidth={1}/>
        <text x={200} y={194} fill="#6B7A99" fontSize={10}>Unvisited</text>
      </g>
    </svg>
  );
}

/* ── Graph SVG ────────────────────────────────────────────────────────────── */
function GraphSVG({ step }: { step: ExecutionStep }) {
  const POS: Record<string,[number,number]> = {
    A:[100,78], B:[235,40], C:[296,148], D:[158,168],
  };
  const EDGES: [string,string,number][] = [["A","B",1],["A","C",4],["B","C",2],["B","D",5],["C","D",1]];
  const vars = step.variables || {};
  const fromNode = safeStr(vars.from ?? vars.node ?? vars.u ?? "");
  const toNode   = safeStr(vars.to   ?? vars.neighbor ?? vars.v ?? "");

  // Parse visited string safely
  const visitedRaw = safeStr(vars.visited ?? "");
  const visitedSet = new Set<string>();
  try {
    const matches = visitedRaw.match(/['"A-D]([A-D])['"A-D]/g)||[];
    matches.forEach(m=>{ const c=m.replace(/['"[\] ]/g,""); if("ABCD".includes(c)) visitedSet.add(c); });
    // Also just scan for bare letters
    (visitedRaw.match(/\b([ABCD])\b/g)||[]).forEach(m=>visitedSet.add(m));
  } catch { /* ignore */ }
  if (fromNode && "ABCD".includes(fromNode)) visitedSet.add(fromNode);

  // Distance labels
  const distMap: Record<string,any> = {};
  try {
    const d = vars.all_dists ?? vars.dists ?? null;
    if (d && typeof d==="object") Object.assign(distMap, d);
    else if (vars.new_dist!=null && toNode) distMap[toNode] = vars.new_dist;
  } catch { /* ignore */ }

  return (
    <svg viewBox="0 0 400 220" style={{ width:"100%", height:200 }}>
      {EDGES.map(([f,t,w])=>{
        const fp=POS[f],tp=POS[t];
        const isActive=(f===fromNode&&t===toNode)||(t===fromNode&&f===toNode);
        const mx=(fp[0]+tp[0])/2, my=(fp[1]+tp[1])/2;
        return (
          <g key={`${f}-${t}`}>
            <line x1={fp[0]} y1={fp[1]} x2={tp[0]} y2={tp[1]}
              stroke={isActive?"#6C8EFF":"rgba(255,255,255,0.12)"} strokeWidth={isActive?2.5:1.5}/>
            <rect x={mx-9} y={my-8} width={18} height={15} rx={3} fill="#0D1020"/>
            <text x={mx} y={my+3} textAnchor="middle" fill={isActive?"#6C8EFF":"#6B7A99"} fontSize={10} fontFamily="monospace">{w}</text>
          </g>
        );
      })}
      {Object.entries(POS).map(([id,[cx,cy]])=>{
        const isFrom=id===fromNode;
        const isTo  =id===toNode&&id!==fromNode;
        const inVis =visitedSet.has(id);
        const fill  =isFrom?"#6C8EFF":isTo?"#A78BFA":inVis?"rgba(52,211,153,0.85)":"#1A2038";
        const stroke=isFrom?"#6C8EFF":isTo?"#A78BFA":inVis?"#34D399":"rgba(255,255,255,0.15)";
        const dist  =distMap[id];
        return (
          <g key={id}>
            <circle cx={cx} cy={cy} r={22} fill={fill} stroke={stroke} strokeWidth={2} style={{ transition:"fill 0.25s,stroke 0.25s" }}/>
            <text x={cx} y={cy+5} textAnchor="middle" fill="white" fontSize={14} fontWeight="bold" fontFamily="monospace">{id}</text>
            {dist!=null && <text x={cx} y={cy+38} textAnchor="middle" fill="#6C8EFF" fontSize={10} fontFamily="monospace">d={safeStr(dist)}</text>}
          </g>
        );
      })}
      {step.output && step.output.length<80 && (
        <text x={200} y={213} textAnchor="middle" fill="#6B7A99" fontSize={10}>{step.output.replace(/\n/g," | ").slice(0,60)}</text>
      )}
      <g>
        <circle cx={44}  cy={207} r={5} fill="#6C8EFF"/><text x={54}  y={211} fill="#6B7A99" fontSize={10}>Processing</text>
        <circle cx={130} cy={207} r={5} fill="#A78BFA"/><text x={140} y={211} fill="#6B7A99" fontSize={10}>Neighbor</text>
        <circle cx={205} cy={207} r={5} fill="#34D399"/><text x={215} y={211} fill="#6B7A99" fontSize={10}>Visited</text>
      </g>
    </svg>
  );
}

/* ── N-Queens board ───────────────────────────────────────────────────────── */
function QueensBoard({ step }: { step: ExecutionStep }) {
  const vars  = step.variables || {};
  const n     = 4;
  const tryR  = safeInt(vars.row, -1);
  const tryC  = safeInt(vars.col, -1);
  const exp   = safeStr(step.explanation);
  const placed: [number,number][] = [];
  try { for (const m of exp.matchAll(/\((\d+),(\d+)\)/g)) placed.push([Number(m[1]),Number(m[2])]); } catch { /* ignore */ }

  return (
    <div className="flex flex-col items-center gap-2">
      <div style={{ display:"grid", gridTemplateColumns:`repeat(${n},1fr)`, gap:2, width:n*36 }}>
        {Array.from({length:n*n},(_,idx)=>{
          const r=Math.floor(idx/n), c=idx%n;
          const isDark=(r+c)%2===1;
          const hasQ=placed.some(([pr,pc])=>pr===r&&pc===c);
          const isTry=r===tryR&&c===tryC;
          return (
            <div key={idx} className="w-8 h-8 flex items-center justify-center text-lg font-bold rounded-sm"
              style={{ background:isTry?"rgba(108,142,255,0.3)":isDark?"#1A2038":"#111525", border:isTry?"1.5px solid #6C8EFF":"1px solid rgba(255,255,255,0.04)" }}>
              {hasQ && <span style={{ color:"#FBBF24" }}>♛</span>}
            </div>
          );
        })}
      </div>
      <p className="text-[11px] text-[#6B7A99]">
        {placed.length>0?`${placed.length} queen${placed.length>1?"s":""} placed`:`Trying row ${tryR}, col ${tryC}`}
      </p>
    </div>
  );
}

/* ── Trie viz ─────────────────────────────────────────────────────────────── */
function TrieViz({ step }: { step: ExecutionStep }) {
  const vars  = step.variables || {};
  const path  = safeStr(vars.path ?? vars.word ?? "");
  const query = safeStr(vars.query ?? "");
  const found = vars.found;
  return (
    <div className="bg-[#080B14] rounded-xl p-3 border border-[rgba(255,255,255,0.06)]">
      <div className="text-[10px] text-[#6B7A99] mb-2 uppercase tracking-widest font-semibold">
        {query ? `Searching: "${query}"` : path ? `Inserting: "${path}"` : "Trie"}
      </div>
      <div className="flex items-center gap-1 flex-wrap min-h-10">
        {path ? path.split("").map((ch,i)=>(
          <div key={i} className="flex items-center gap-1">
            <div className="w-8 h-8 rounded-lg bg-[rgba(108,142,255,0.15)] border border-[#6C8EFF] text-[#6C8EFF] font-mono text-[13px] font-bold flex items-center justify-center">{ch}</div>
            {i<path.length-1&&<span className="text-[#6B7A99] text-[11px]">→</span>}
          </div>
        )) : <span className="text-[12px] text-[#6B7A99]">root node</span>}
      </div>
      {found!=null && (
        <div className={`mt-2 text-[11px] font-semibold ${found?"text-[#34D399]":"text-[#F87171]"}`}>
          {found ? "✓ Found in trie" : "✗ Not found"}
        </div>
      )}
    </div>
  );
}

/* ── HashMap viz ──────────────────────────────────────────────────────────── */
function HashMapViz({ step }: { step: ExecutionStep }) {
  const vars   = step.variables || {};
  const mapStr = safeStr(vars.map ?? vars.seen ?? vars.prefix_map ?? vars.pmap ?? "");
  if (!mapStr || !mapStr.includes(":")) return null;
  const pairs  = mapStr.replace(/[{}]/g,"").split(",").map(p=>p.trim()).filter(Boolean).slice(0,10);
  if (!pairs.length) return null;
  return (
    <div className="flex gap-1.5 flex-wrap">
      {pairs.map((p,i)=>(
        <div key={i} className="px-2.5 py-1.5 rounded-lg bg-[rgba(167,139,250,0.12)] border border-[rgba(167,139,250,0.25)] font-mono text-[11px] text-[#A78BFA]">{p}</div>
      ))}
    </div>
  );
}

/* ── Bit display ──────────────────────────────────────────────────────────── */
function BitViz({ step }: { step: ExecutionStep }) {
  const arr = safeList(step.array_state);
  if (arr.length !== 8) return null;
  const active = safeList(step.active_indices);
  return (
    <div>
      <div className="flex gap-1 mb-1">
        {arr.map((bit, i) => (
          <div key={i} className="w-9 h-9 rounded-lg flex items-center justify-center font-mono text-[13px] font-bold border-2 transition-all"
            style={{
              background: active.includes(i) ? "#6C8EFF" : bit ? "rgba(52,211,153,0.2)" : "#1A2038",
              borderColor: active.includes(i) ? "#6C8EFF" : bit ? "#34D399" : "rgba(255,255,255,0.08)",
              color: active.includes(i) ? "#fff" : bit ? "#34D399" : "#6B7A99",
            }}>{bit}</div>
        ))}
      </div>
      <div className="flex gap-1">
        {arr.map((_,i) => (
          <div key={i} className="w-9 text-center text-[9px] text-[#6B7A99] font-mono">{7-i}</div>
        ))}
      </div>
      <p className="text-[11px] text-[#6B7A99] mt-1">
        = {parseInt(arr.join(""), 2)} (decimal) | {arr.filter(Boolean).length} set bit{arr.filter(Boolean).length!==1?"s":""}
      </p>
    </div>
  );
}

/* ── DP table ─────────────────────────────────────────────────────────────── */
function DPTable({ step }: { step: ExecutionStep }) {
  const arr    = safeList(step.array_state).filter((v): v is number => typeof v === "number");
  const active = safeList(step.active_indices);
  if (arr.length === 0) return null;
  const show = arr.slice(0, 20);
  return (
    <div className="flex gap-1 flex-wrap" style={{ paddingBottom:22 }}>
      {show.map((v,i) => {
        const isInf = v > 1e8;
        const isActive = active.includes(i);
        const col = isActive ? "#6C8EFF" : isInf ? "#6B7A99" : v === 0 ? "#6B7A99" : v > 0 ? "#34D399" : "#F87171";
        return (
          <div key={i} className="relative">
            <div className="w-9 h-9 rounded-lg border flex items-center justify-center font-mono text-[11px] font-bold"
              style={{ background:isActive?"rgba(108,142,255,0.2)":isInf?"#1A2038":`${col}22`, borderColor:isActive?"#6C8EFF":isInf?"rgba(255,255,255,0.08)":col, color:col }}>
              {isInf?"∞":v}
            </div>
            <span className="absolute text-[9px] text-[#6B7A99] font-mono left-1/2 -translate-x-1/2" style={{ bottom:-16 }}>{i}</span>
          </div>
        );
      })}
    </div>
  );
}

/* ── Type detector ────────────────────────────────────────────────────────── */
function detectTypes(algo: string, step: ExecutionStep) {
  const a = algo.toLowerCase().replace(/ /g,"_");
  const stackArr = Array.isArray(step.stack_state) ? step.stack_state : null;
  const hasArr   = Array.isArray(step.array_state) && step.array_state.length > 0;

  const isTree   = ["tree_dfs","tree_bfs","tree_height","lca","validate_bst","inorder","preorder","postorder"].some(k=>a.includes(k));
  const isGraph  = ["dijkstra","bellman_ford","floyd_warshall","kruskal","prim","topological_sort","union_find","bipartite","bfs","dfs"].some(k=>a.includes(k)) && !isTree;
  const isRec    = ["fibonacci","factorial","tower_of_hanoi","permutation","subset","combination"].some(k=>a.includes(k));
  const isQueens = a.includes("n_queen");
  const isTrie   = a.includes("trie");
  const isBit    = ["power_of_two","count_set_bits","single_number"].some(k=>a.includes(k));
  const isDP     = ["climbing_stair","house_robber","coin_change","knapsack","lcs","lis","edit_distance","partition","palindromic"].some(k=>a.includes(k));
  const isStack  = ["stack_ops","valid_parentheses","next_greater","daily_temp","evaluate_postfix","largest_rect","min_stack","circular_queue"].some(k=>a.includes(k));
  const isHash   = ["two_sum","group_anagram","longest_consecutive","subarray_sum"].some(k=>a.includes(k));

  const types: string[] = [];
  if (isTree)              types.push("tree");
  if (isGraph)             types.push("graph");
  if (isQueens)            types.push("queens");
  if (isTrie)              types.push("trie");
  if (isBit && hasArr)     types.push("bits");
  if (isRec && !isQueens && stackArr && stackArr.length>0) types.push("callstack");
  if (isDP && hasArr)      types.push("dp");
  else if (hasArr && !isTree && !isGraph && !isBit) types.push("array");
  if (isStack && stackArr) types.push("stack");
  else if (!isTree&&!isGraph&&!isRec&&!isStack && stackArr && stackArr.length>0) types.push("stack");
  if (isHash)              types.push("hashmap");
  return types;
}

/* ── Main panel ───────────────────────────────────────────────────────────── */
export default function VisualizationPanel() {
  const { steps, currentStep, isLoading, error, algorithm } = useVisualizerStore();
  const step: ExecutionStep | null = steps.length>0 && currentStep<steps.length ? steps[currentStep] : null;
  const prevVars = (currentStep>0 && steps[currentStep-1]) ? steps[currentStep-1].variables||{} : {};
  const types = step ? detectTypes(algorithm, step) : [];

  return (
    <div className="flex flex-col h-full overflow-hidden bg-[#080B14]">
      {/* Header */}
      <div className="flex items-center gap-2 px-4 py-3 border-b border-[rgba(255,255,255,0.06)] bg-[#0D1020] flex-shrink-0">
        <Cpu size={14} className="text-[#6B7A99]"/>
        <span className="text-[13px] font-semibold">Visualization</span>
        {algorithm && (
          <span className="ml-auto text-[11px] px-2.5 py-0.5 rounded-full bg-[rgba(108,142,255,0.15)] text-[#6C8EFF] border border-[rgba(108,142,255,0.25)] font-medium">{algorithm}</span>
        )}
      </div>

      {/* Body */}
      <div className="flex-1 overflow-y-auto px-4 py-3 space-y-3">

        {isLoading && (
          <div className="flex flex-col items-center justify-center h-48 gap-3">
            <div className="w-8 h-8 border-2 border-[rgba(255,255,255,0.1)] border-t-[#6C8EFF] rounded-full animate-spin"/>
            <p className="text-[12px] text-[#6B7A99]">Generating visualization…</p>
          </div>
        )}

        {!isLoading && error && (
          <div className="rounded-xl border border-[rgba(248,113,113,0.3)] bg-[rgba(248,113,113,0.08)] p-4 space-y-2">
            <p className="text-[13px] text-[#F87171] font-semibold">Error</p>
            <p className="text-[12px] text-[#F87171]">{error}</p>
            <div className="bg-[#080B14] rounded-lg p-2 mt-1">
              <p className="text-[10px] text-[#6B7A99] mb-1">Start backend:</p>
              <code className="text-[11px] text-[#34D399] font-mono">cd backend && uvicorn main:app --reload --port 8000</code>
            </div>
          </div>
        )}

        {!isLoading && !error && steps.length===0 && (
          <div className="flex flex-col items-center justify-center h-52 gap-4 text-center">
            <div className="w-14 h-14 rounded-2xl bg-[#1A2038] border border-[rgba(255,255,255,0.06)] flex items-center justify-center">
              <Cpu size={24} className="text-[#6B7A99]"/>
            </div>
            <div>
              <p className="text-[14px] text-[#A8B4D0] font-medium">Paste code → click Visualize</p>
              <p className="text-[11px] text-[#6B7A99] mt-1">or pick an algorithm from the sidebar</p>
            </div>
          </div>
        )}

        {step && (
          <AnimatePresence mode="wait">
            <motion.div key={currentStep}
              initial={{ opacity:0, y:5 }} animate={{ opacity:1, y:0 }} exit={{ opacity:0, y:-4 }}
              transition={{ duration:0.14 }} className="space-y-3">

              {/* Step card */}
              <div className="flex items-start gap-3 p-3 rounded-xl bg-[#1A2038] border border-[rgba(255,255,255,0.08)]">
                <div className="w-7 h-7 rounded-lg flex items-center justify-center text-[12px] font-bold text-white flex-shrink-0"
                  style={{ background:"linear-gradient(135deg,#6C8EFF,#A78BFA)" }}>{currentStep+1}</div>
                <div className="min-w-0 flex-1">
                  <p className="text-[13px] font-medium text-white leading-snug">{step.description||"—"}</p>
                  <p className="text-[11px] text-[#6C8EFF] font-mono mt-1 truncate">{step.line_code||""}</p>
                </div>
              </div>

              {/* Explanation */}
              {step.explanation && step.explanation!==step.description && (
                <div className="p-3 rounded-xl bg-[rgba(167,139,250,0.07)] border border-[rgba(167,139,250,0.18)]">
                  <p className="text-[10px] font-semibold text-[#A78BFA] uppercase tracking-widest mb-1">Explanation</p>
                  <p className="text-[12px] text-[#A8B4D0] leading-relaxed">{step.explanation}</p>
                </div>
              )}

              {/* Tree */}
              {types.includes("tree") && (
                <div><SL label="Binary Search Tree"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-2 overflow-hidden"><TreeSVG step={step}/></div>
                </div>
              )}

              {/* Graph */}
              {types.includes("graph") && (
                <div><SL label="Graph"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-2 overflow-hidden"><GraphSVG step={step}/></div>
                </div>
              )}

              {/* N-Queens */}
              {types.includes("queens") && (
                <div><SL label="4×4 Board"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-4 flex justify-center"><QueensBoard step={step}/></div>
                </div>
              )}

              {/* Trie */}
              {types.includes("trie") && (
                <div><SL label="Trie"/><TrieViz step={step}/></div>
              )}

              {/* Bit pattern */}
              {types.includes("bits") && (
                <div><SL label="Bit Pattern"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-3"><BitViz step={step}/></div>
                </div>
              )}

              {/* Call stack */}
              {types.includes("callstack") && Array.isArray(step.stack_state) && step.stack_state.length>0 && (
                <div><SL label={`Call Stack — depth ${step.stack_state.length}`}/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-3"><CallStack items={step.stack_state}/></div>
                </div>
              )}

              {/* DP table */}
              {types.includes("dp") && Array.isArray(step.array_state) && step.array_state.length>0 && (
                <div><SL label="DP Table"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-3" style={{ paddingBottom:28 }}><DPTable step={step}/></div>
                </div>
              )}

              {/* Array */}
              {types.includes("array") && Array.isArray(step.array_state) && step.array_state.length>0 && (
                <div><SL label="Array"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-3"><ArrayViz step={step}/></div>
                </div>
              )}

              {/* Stack */}
              {types.includes("stack") && Array.isArray(step.stack_state) && (
                <div><SL label="Stack"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-3"><StackViz items={step.stack_state}/></div>
                </div>
              )}

              {/* HashMap */}
              {types.includes("hashmap") && (
                <div><SL label="HashMap"/>
                  <div className="rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] p-3"><HashMapViz step={step}/></div>
                </div>
              )}

              {/* Variables */}
              {step.variables && Object.keys(step.variables).length>0 && (
                <div><SL label="Variables"/><VarsPanel vars={step.variables} prev={prevVars}/></div>
              )}

              {/* Output */}
              {step.output && (
                <div><SL label="Output"/>
                  <div className="bg-[#080B14] rounded-xl p-3 font-mono text-[12px] text-[#34D399] whitespace-pre leading-relaxed max-h-32 overflow-y-auto border border-[rgba(52,211,153,0.12)]">
                    {step.output}
                  </div>
                </div>
              )}

            </motion.div>
          </AnimatePresence>
        )}
      </div>

      <Timeline/>
    </div>
  );
}
