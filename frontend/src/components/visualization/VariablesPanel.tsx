"use client";
import { motion, AnimatePresence } from "framer-motion";
import { useRef, useEffect, useState } from "react";

interface Props {
  variables: Record<string, any>;
}

export default function VariablesPanel({ variables }: Props) {
  const prevRef = useRef<Record<string, any>>({});
  const [changed, setChanged] = useState<Set<string>>(new Set());

  useEffect(() => {
    const newChanged = new Set<string>();
    for (const key of Object.keys(variables)) {
      if (prevRef.current[key] !== variables[key]) {
        newChanged.add(key);
      }
    }
    setChanged(newChanged);
    prevRef.current = { ...variables };
    const t = setTimeout(() => setChanged(new Set()), 600);
    return () => clearTimeout(t);
  }, [variables]);

  const entries = Object.entries(variables);
  if (entries.length === 0) return null;

  return (
    <div className="grid grid-cols-3 gap-2">
      {entries.map(([key, val]) => {
        const isChanged = changed.has(key);
        return (
          <motion.div
            key={key}
            animate={isChanged ? { scale: [0.94, 1.06, 1] } : { scale: 1 }}
            transition={{ duration: 0.35 }}
            className={`rounded-xl p-3 text-center border transition-all duration-300 ${
              isChanged
                ? "bg-[rgba(108,142,255,0.12)] border-[#6C8EFF]"
                : "bg-[#1A2038] border-[rgba(255,255,255,0.08)]"
            }`}
          >
            <p className="text-[10px] text-[#6B7A99] font-mono mb-1">{key}</p>
            <p
              className={`text-lg font-bold font-mono leading-none transition-colors ${
                isChanged ? "text-[#6C8EFF]" : "text-[#F0F4FF]"
              }`}
            >
              {val === null || val === undefined ? "—" : String(val).length > 8 ? String(val).slice(0, 8) + "…" : String(val)}
            </p>
          </motion.div>
        );
      })}
    </div>
  );
}
