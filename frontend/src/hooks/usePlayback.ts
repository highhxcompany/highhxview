import { useEffect, useRef } from "react";
import { useVisualizerStore } from "@/store/visualizer";

export function usePlayback() {
  const { isPlaying, speed, steps, currentStep, nextStep, setIsPlaying } = useVisualizerStore();
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null);

  useEffect(() => {
    if (timerRef.current) clearInterval(timerRef.current);

    if (isPlaying && steps.length > 0) {
      timerRef.current = setInterval(() => {
        const state = useVisualizerStore.getState();
        if (state.currentStep < state.steps.length - 1) {
          state.nextStep();
        } else {
          state.setIsPlaying(false);
        }
      }, speed);
    }

    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [isPlaying, speed, steps.length]);

  return { isPlaying, currentStep, totalSteps: steps.length };
}
