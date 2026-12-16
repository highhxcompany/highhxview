"use client";
import { useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { Zap, LayoutDashboard, Clock, Code2, Settings, ChevronDown, ChevronRight, Download } from "lucide-react";
import { useVisualizerStore } from "@/store/visualizer";
import { EXAMPLES, CATEGORIES } from "@/lib/examples";

const NAV = [
  { label: "Editor", href: "/editor", icon: Code2 },
  { label: "Dashboard", href: "/dashboard", icon: LayoutDashboard },
  { label: "History", href: "/dashboard/history", icon: Clock },
];

export default function Sidebar() {
  const pathname = usePathname();
  const router = useRouter();
  const { setCode, setLanguage } = useVisualizerStore();
  const [openCats, setOpenCats] = useState<Set<string>>(new Set(["Sorting", "Search"]));

  function loadExample(ex: (typeof EXAMPLES)[0]) {
    setCode(ex.code);
    setLanguage(ex.language);
    router.push("/editor");
  }

  function toggleCat(cat: string) {
    setOpenCats(prev => {
      const n = new Set(prev);
      n.has(cat) ? n.delete(cat) : n.add(cat);
      return n;
    });
  }

  return (
    <aside className="w-[210px] min-w-[210px] flex flex-col bg-[#0D1020] border-r border-[rgba(255,255,255,0.06)] py-4 px-3 z-10 overflow-hidden">
      {/* Logo */}
      <div className="flex items-center gap-2.5 px-2 mb-4 flex-shrink-0">
        <div className="w-7 h-7 rounded-lg flex items-center justify-center bg-gradient-to-br from-[#6C8EFF] to-[#A78BFA]">
          <Zap size={14} className="text-white" />
        </div>
        <span className="text-sm font-semibold" style={{ background: "linear-gradient(135deg,#6C8EFF,#A78BFA)", WebkitBackgroundClip: "text", WebkitTextFillColor: "transparent" }}>
          CodeVis AI
        </span>
      </div>

      {/* Main Nav */}
      <div className="flex-shrink-0 mb-2">
        <p className="text-[9px] font-semibold text-[#6B7A99] uppercase tracking-widest px-2 mb-1">Workspace</p>
        {NAV.map(({ label, href, icon: Icon }) => {
          const active = pathname === href || (href !== "/" && pathname.startsWith(href));
          return (
            <button key={href} onClick={() => router.push(href)}
              className={`flex items-center gap-2 px-2 py-2 rounded-lg text-[12px] font-medium w-full text-left transition-all mb-0.5 ${
                active ? "bg-[#1F2640] text-[#6C8EFF] border border-[rgba(108,142,255,0.2)]"
                       : "text-[#A8B4D0] hover:bg-[#1A2038] hover:text-white"
              }`}>
              <Icon size={14} /> {label}
            </button>
          );
        })}
      </div>

      {/* Scrollable algorithms list */}
      <div className="flex-1 overflow-y-auto min-h-0">
        <p className="text-[9px] font-semibold text-[#6B7A99] uppercase tracking-widest px-2 mb-1">Algorithms</p>
        {CATEGORIES.map(cat => {
          const catEx = EXAMPLES.filter(e => e.category === cat);
          const isOpen = openCats.has(cat);
          return (
            <div key={cat} className="mb-0.5">
              <button onClick={() => toggleCat(cat)}
                className="flex items-center gap-1.5 px-2 py-1.5 rounded-lg text-[11px] font-semibold text-[#6B7A99] hover:text-[#A8B4D0] hover:bg-[#1A2038] w-full text-left transition-all">
                {isOpen ? <ChevronDown size={10} /> : <ChevronRight size={10} />}
                <span className="flex-1">{cat}</span>
                <span className="text-[9px] bg-[#1A2038] px-1.5 py-0.5 rounded-full border border-[rgba(255,255,255,0.06)]">{catEx.length}</span>
              </button>
              {isOpen && (
                <div className="ml-2.5 border-l border-[rgba(255,255,255,0.06)] pl-2 mb-1">
                  {catEx.map(ex => (
                    <button key={ex.id} onClick={() => loadExample(ex)}
                      className="flex items-center gap-2 px-2 py-1.5 rounded-lg text-[11px] text-[#6B7A99] hover:bg-[#1A2038] hover:text-[#A8B4D0] w-full text-left transition-all">
                      <span className="w-1 h-1 rounded-full bg-[#6C8EFF] opacity-40 flex-shrink-0" />
                      {ex.name}
                    </button>
                  ))}
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* Bottom */}
      <div className="flex-shrink-0 border-t border-[rgba(255,255,255,0.06)] pt-2 mt-2">
        <button className="flex items-center gap-2 px-2 py-2 rounded-lg text-[12px] font-medium text-[#34D399] hover:bg-[#1A2038] w-full text-left transition-all mb-1">
          <Download size={13} /> Export MP4
        </button>
        <div className="flex items-center gap-2 px-2 py-1.5">
          <div className="w-6 h-6 rounded-full bg-gradient-to-br from-[#6C8EFF] to-[#A78BFA] flex items-center justify-center text-[10px] font-bold flex-shrink-0">A</div>
          <div className="min-w-0 flex-1">
            <p className="text-[11px] font-medium truncate">Alex Chen</p>
            <p className="text-[10px] text-[#6B7A99]">Free Plan</p>
          </div>
          <Settings size={12} className="text-[#6B7A99] cursor-pointer hover:text-white flex-shrink-0" />
        </div>
      </div>
    </aside>
  );
}
