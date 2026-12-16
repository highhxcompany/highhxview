"use client";
import { useEffect, useRef } from "react";
import { motion } from "framer-motion";
import {
  SkipBack, Play, Pause, SkipForward, RotateCcw,
} from "lucide-react";
import { useVisualizerStore } from "@/store/visualizer";

export default function TimelineControls() {
  const {
    steps, currentStep, isPlaying, speed,
    nextStep, prevStep, setIsPlaying, setCurrentStep, setSpeed, reset,
  } = useVisualizerStore();

  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null);

  useEffect(() => {
    if (isPlaying) {
      timerRef.current = setInterval(() => {
        const { currentStep, steps } = useVisualizerStore.getState();
        if (currentStep < steps.length - 1) {
          useVisualizerStore.getState().nextStep();
        } else {
          useVisualizerStore.getState().setIsPlaying(false);
        }
      }, speed);
    }
    return () => { if (timerRef.current) clearInterval(timerRef.current); };
  }, [isPlaying, speed]);

  if (steps.length === 0) return null;

  const progress = steps.length > 1 ? (currentStep / (steps.length - 1)) * 100 : 0;

  function scrub(e: React.MouseEvent<HTMLDivElement>) {
    const rect = e.currentTarget.getBoundingClientRect();
    const pct = (e.clientX - rect.left) / rect.width;
    const idx = Math.round(pct * (steps.length - 1));
    setCurrentStep(Math.max(0, Math.min(steps.length - 1, idx)));
  }

  return (
    <div className="border-t border-[rgba(255,255,255,0.06)] bg-[#0D1020] px-4 py-3 flex-shrink-0">
      {/* Progress track */}
      <div
        className="h-1 bg-[#1A2038] rounded-full mb-3 cursor-pointer relative overflow-hidden"
        onClick={scrub}
      >
        <motion.div
          className="h-full rounded-full"
          style={{ background: "linear-gradient(90deg,#6C8EFF,#A78BFA)", width: `${progress}%` }}
          transition={{ duration: 0.15 }}
        />
      </div>

      {/* Controls */}
      <div className="flex items-center gap-2">
        <button
          onClick={reset}
          className="w-7 h-7 rounded-lg bg-[#1A2038] border border-[rgba(255,255,255,0.08)] flex items-center justify-center text-[#A8B4D0] hover:text-white hover:bg-[#1F2640] transition-all"
        >
          <RotateCcw size={12} />
        </button>
        <button
          onClick={() => prevStep()}
          className="w-7 h-7 rounded-lg bg-[#1A2038] border border-[rgba(255,255,255,0.08)] flex items-center justify-center text-[#A8B4D0] hover:text-white hover:bg-[#1F2640] transition-all"
        >
          <SkipBack size={13} />
        </button>
        <button
          onClick={() => setIsPlaying(!isPlaying)}
          className="w-8 h-8 rounded-lg flex items-center justify-center text-white transition-all"
          style={{ background: isPlaying ? "#6C8EFF" : "linear-gradient(135deg,#6C8EFF,#A78BFA)" }}
        >
          {isPlaying ? <Pause size={14} /> : <Play size={14} />}
        </button>
        <button
          onClick={() => nextStep()}
          className="w-7 h-7 rounded-lg bg-[#1A2038] border border-[rgba(255,255,255,0.08)] flex items-center justify-center text-[#A8B4D0] hover:text-white hover:bg-[#1F2640] transition-all"
        >
          <SkipForward size={13} />
        </button>

        <span className="text-[12px] text-[#6B7A99] font-mono ml-1">
          {currentStep + 1} / {steps.length}
        </span>

        <select
          value={speed}
          onChange={(e) => setSpeed(Number(e.target.value))}
          className="ml-auto bg-[#1A2038] border border-[rgba(255,255,255,0.08)] text-[#A8B4D0] text-[11px] px-2 py-1 rounded-lg cursor-pointer outline-none"
        >
          <option value={2000}>0.5×</option>
          <option value={1000}>1×</option>
          <option value={500}>2×</option>
          <option value={250}>4×</option>
        </select>
      </div>
    </div>
  );
}
