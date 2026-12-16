"use client";
import { motion } from "framer-motion";
import { useRouter } from "next/navigation";
import { Zap, Play, ArrowRight } from "lucide-react";
import { useVisualizerStore } from "@/store/visualizer";
import { EXAMPLES, CATEGORIES } from "@/lib/examples";

const FEATURES = [
  { icon:"🧠", bg:"rgba(108,142,255,0.12)", title:"88+ Algorithms", desc:"Sorting, Graphs, Trees, DP, Strings, Backtracking — all rule-based. No AI API needed." },
  { icon:"✨", bg:"rgba(167,139,250,0.12)", title:"Animated Visuals", desc:"Array bars, BST nodes, graph edges, call stacks — all update live with each step." },
  { icon:"🌳", bg:"rgba(52,211,153,0.12)", title:"Tree & Graph SVG", desc:"Binary trees and weighted graphs rendered as interactive SVG with highlighted nodes." },
  { icon:"📊", bg:"rgba(244,114,182,0.12)", title:"DP Tables", desc:"Dynamic programming solutions show the full dp[] array updating as it fills." },
  { icon:"🎮", bg:"rgba(251,191,36,0.12)", title:"Full Timeline", desc:"Play, pause, step forward/back, scrub progress bar, adjust 0.5× to 4× speed." },
  { icon:"💾", bg:"rgba(52,211,153,0.12)", title:"Save Projects", desc:"Save visualizations to the FastAPI backend and reload them from History." },
];

const FEATURED_IDS = ["bubble","dijkstra","fibonacci","knapsack","kmp","n_queens"];

export default function DashboardPage() {
  const router = useRouter();
  const { setCode, setLanguage } = useVisualizerStore();

  function load(ex: (typeof EXAMPLES)[0]) {
    setCode(ex.code); setLanguage(ex.language); router.push("/editor");
  }

  const featured = EXAMPLES.filter(e => FEATURED_IDS.includes(e.id));

  return (
    <div className="h-full overflow-y-auto">
      {/* Hero */}
      <div className="relative overflow-hidden px-10 pt-14 pb-8">
        <div className="absolute inset-0 pointer-events-none overflow-hidden">
          <div className="absolute w-96 h-96 -top-32 -left-32 opacity-20 blur-3xl rounded-full" style={{ background: "#6C8EFF" }} />
          <div className="absolute w-72 h-72 top-0 right-0 opacity-15 blur-3xl rounded-full" style={{ background: "#A78BFA" }} />
        </div>
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5 }} className="relative z-10 max-w-2xl">
          <div className="inline-flex items-center gap-2 bg-[#1A2038] border border-[rgba(255,255,255,0.10)] px-3 py-1.5 rounded-full text-[11px] text-[#A8B4D0] mb-5">
            <span className="w-1.5 h-1.5 rounded-full bg-[#34D399] animate-pulse" />
            88+ algorithms · SVG trees & graphs · No AI APIs
          </div>
          <h1 className="text-5xl font-bold leading-[1.1] mb-4">
            See your code{" "}
            <span style={{ background: "linear-gradient(135deg,#6C8EFF,#A78BFA)", WebkitBackgroundClip: "text", WebkitTextFillColor: "transparent" }}>come alive</span>
          </h1>
          <p className="text-[16px] text-[#A8B4D0] leading-relaxed mb-8 max-w-lg">
            Paste any algorithm and watch it execute step-by-step. Arrays animate, trees highlight, graphs show shortest paths — all rendered live.
          </p>
          <div className="flex items-center gap-3">
            <button onClick={() => router.push("/editor")}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl text-[14px] font-semibold text-white hover:opacity-85 transition-opacity"
              style={{ background: "linear-gradient(135deg,#6C8EFF,#A78BFA)" }}>
              <Zap size={15} /> Start Visualizing
            </button>
            <button onClick={() => load(EXAMPLES[0])}
              className="flex items-center gap-2 px-5 py-2.5 rounded-xl text-[14px] font-medium text-[#A8B4D0] bg-[#1A2038] border border-[rgba(255,255,255,0.08)] hover:border-[rgba(255,255,255,0.18)] hover:text-white transition-all">
              <Play size={14} /> Demo: Bubble Sort
            </button>
          </div>
        </motion.div>
      </div>

      {/* Featured */}
      <div className="px-10 pb-8">
        <p className="text-[11px] font-semibold text-[#6B7A99] uppercase tracking-widest mb-4">Featured Algorithms</p>
        <div className="grid grid-cols-3 gap-3">
          {featured.map((ex, i) => (
            <motion.button key={ex.id} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.06 }}
              onClick={() => load(ex)}
              className="group text-left p-4 rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] hover:border-[rgba(108,142,255,0.3)] hover:bg-[#111525] transition-all">
              <div className="flex items-center justify-between mb-2">
                <p className="text-[13px] font-semibold group-hover:text-[#6C8EFF] transition-colors">{ex.name}</p>
                <span className="text-[9px] font-semibold uppercase px-1.5 py-0.5 rounded-full bg-[#1A2038] text-[#6B7A99]">{ex.category}</span>
              </div>
              <p className="text-[10px] text-[#6B7A99] font-mono uppercase mb-2">{ex.language}</p>
              <ArrowRight size={13} className="text-[#6B7A99] group-hover:text-[#6C8EFF] transition-colors" />
            </motion.button>
          ))}
        </div>
      </div>

      {/* Categories */}
      <div className="px-10 pb-8">
        <p className="text-[11px] font-semibold text-[#6B7A99] uppercase tracking-widest mb-4">Browse by Category</p>
        <div className="grid grid-cols-4 gap-3">
          {CATEGORIES.map((cat, i) => {
            const count = EXAMPLES.filter(e => e.category === cat).length;
            const first = EXAMPLES.find(e => e.category === cat)!;
            return (
              <motion.button key={cat} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.03 }}
                onClick={() => load(first)}
                className="group p-4 rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] hover:border-[rgba(108,142,255,0.2)] hover:bg-[#111525] transition-all text-left">
                <p className="text-[13px] font-semibold mb-1 group-hover:text-[#6C8EFF] transition-colors">{cat}</p>
                <p className="text-[11px] text-[#6B7A99]">{count} algorithm{count !== 1 ? "s" : ""}</p>
              </motion.button>
            );
          })}
        </div>
      </div>

      {/* Features */}
      <div className="px-10 pb-12">
        <p className="text-[11px] font-semibold text-[#6B7A99] uppercase tracking-widest mb-4">What's Visualized</p>
        <div className="grid grid-cols-3 gap-4">
          {FEATURES.map((f, i) => (
            <motion.div key={f.title} initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}
              className="p-5 rounded-xl bg-[#0D1020] border border-[rgba(255,255,255,0.06)] hover:border-[rgba(255,255,255,0.1)] transition-all">
              <div className="w-9 h-9 rounded-lg flex items-center justify-center text-lg mb-3" style={{ background: f.bg }}>{f.icon}</div>
              <p className="text-[13px] font-semibold mb-1.5">{f.title}</p>
              <p className="text-[12px] text-[#6B7A99] leading-relaxed">{f.desc}</p>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}
