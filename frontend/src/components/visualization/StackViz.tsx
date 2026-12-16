"use client";
import { motion, AnimatePresence } from "framer-motion";

interface Props {
  stackState: string[];
}

export default function StackViz({ stackState }: Props) {
  if (!stackState) return null;
  const items = [...stackState].reverse();

  return (
    <div className="flex flex-col gap-1.5">
      {items.length === 0 && (
        <p className="text-[12px] text-[#6B7A99] text-center py-3">Stack is empty</p>
      )}
      <AnimatePresence>
        {items.map((item, idx) => {
          const isTop = idx === 0;
          return (
            <motion.div
              key={`${item}-${idx}`}
              initial={{ opacity: 0, x: -12 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: 12 }}
              transition={{ type: "spring", stiffness: 350, damping: 25 }}
              className={`flex items-center gap-2.5 px-3 py-2 rounded-lg border font-mono text-sm transition-all ${
                isTop
                  ? "bg-[rgba(108,142,255,0.12)] border-[#6C8EFF] text-[#6C8EFF]"
                  : "bg-[#1A2038] border-[rgba(255,255,255,0.08)] text-[#A8B4D0]"
              }`}
            >
              <span className="text-[10px] text-[#6B7A99] w-5 text-right">{stackState.length - 1 - idx}</span>
              <span className="flex-1">{item}</span>
              {isTop && (
                <span className="text-[9px] bg-[#6C8EFF] text-white px-1.5 py-0.5 rounded-full">
                  TOP
                </span>
              )}
            </motion.div>
          );
        })}
      </AnimatePresence>
    </div>
  );
}
