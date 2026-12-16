"use client";
import { motion, AnimatePresence } from "framer-motion";
import { useVisualizerStore } from "@/store/visualizer";

interface Props {
  array: number[];
  activeIndices: number[];
  comparingIndices: number[];
  sortedIndices: number[];
  isSwap?: boolean;
}

export default function ArrayViz({ array, activeIndices, comparingIndices, sortedIndices, isSwap }: Props) {
  if (!array || array.length === 0) return null;

  function getCellStyle(idx: number) {
    if (sortedIndices.includes(idx)) return "sorted";
    if (activeIndices.includes(idx)) return "active";
    if (comparingIndices.includes(idx)) return "comparing";
    return "default";
  }

  const STYLES = {
    active: {
      bg: "bg-[#6C8EFF]",
      border: "border-[#6C8EFF]",
      text: "text-white",
      shadow: "shadow-[0_8px_24px_rgba(108,142,255,0.5)]",
      y: -8,
    },
    comparing: {
      bg: "bg-[rgba(167,139,250,0.15)]",
      border: "border-[#A78BFA]",
      text: "text-[#A78BFA]",
      shadow: "",
      y: -4,
    },
    sorted: {
      bg: "bg-[rgba(52,211,153,0.12)]",
      border: "border-[#34D399]",
      text: "text-[#34D399]",
      shadow: "",
      y: 0,
    },
    default: {
      bg: "bg-[#1A2038]",
      border: "border-[rgba(255,255,255,0.10)]",
      text: "text-[#F0F4FF]",
      shadow: "",
      y: 0,
    },
  };

  const maxVal = Math.max(...array);

  return (
    <div className="space-y-4">
      {/* Bar chart */}
      <div className="flex items-end gap-1.5 h-24 px-2">
        {array.map((val, idx) => {
          const style = STYLES[getCellStyle(idx)];
          const heightPct = (val / maxVal) * 100;
          return (
            <motion.div
              key={idx}
              layout
              className={`flex-1 rounded-t-sm ${style.bg} border-t ${style.border} transition-colors duration-300`}
              style={{ height: `${heightPct}%`, minWidth: 12 }}
              animate={{ height: `${heightPct}%` }}
              transition={{ type: "spring", stiffness: 300, damping: 25 }}
            />
          );
        })}
      </div>

      {/* Cell boxes */}
      <div className="flex gap-1.5 flex-wrap pb-5">
        {array.map((val, idx) => {
          const type = getCellStyle(idx);
          const style = STYLES[type];
          return (
            <motion.div
              key={idx}
              layout
              animate={{
                y: style.y,
                scale: type === "active" ? 1.05 : 1,
              }}
              transition={{
                type: "spring",
                stiffness: 400,
                damping: 25,
                ...(isSwap && type !== "default" ? { duration: 0.4 } : {}),
              }}
              className={`relative w-11 h-11 rounded-xl border flex items-center justify-center font-mono text-sm font-bold transition-colors duration-300 ${style.bg} ${style.border} ${style.text} ${style.shadow}`}
            >
              {val}
              <span className="absolute -bottom-5 text-[10px] text-[#6B7A99] font-mono">
                [{idx}]
              </span>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}
