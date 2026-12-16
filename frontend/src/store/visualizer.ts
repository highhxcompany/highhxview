import { create } from "zustand";

export interface ExecutionStep {
  step: number;
  line: number;
  line_code: string;
  description: string;
  explanation: string;
  variables: Record<string, any>;
  array_state: number[];
  active_indices: number[];
  comparing_indices: number[];
  sorted_indices: number[];
  swap: boolean;
  output?: string | null;
  stack_state?: string[];
}

interface VisualizerState {
  code: string;
  language: string;
  steps: ExecutionStep[];
  currentStep: number;
  isPlaying: boolean;
  speed: number;
  algorithm: string;
  isLoading: boolean;
  error: string | null;

  setCode: (code: string) => void;
  setLanguage: (lang: string) => void;
  setSteps: (steps: ExecutionStep[], algorithm: string) => void;
  setCurrentStep: (n: number) => void;
  nextStep: () => void;
  prevStep: () => void;
  setIsPlaying: (v: boolean) => void;
  setSpeed: (ms: number) => void;
  setLoading: (v: boolean) => void;
  setError: (e: string | null) => void;
  reset: () => void;
}

export const useVisualizerStore = create<VisualizerState>((set, get) => ({
  code: "",
  language: "python",
  steps: [],
  currentStep: 0,
  isPlaying: false,
  speed: 900,
  algorithm: "",
  isLoading: false,
  error: null,

  setCode: (code) => set({ code }),
  setLanguage: (language) => set({ language }),
  setSteps: (steps, algorithm) => set({ steps, algorithm, currentStep: 0, error: null, isPlaying: false }),
  setCurrentStep: (n) => set({ currentStep: n }),
  nextStep: () => {
    const { currentStep, steps } = get();
    if (currentStep < steps.length - 1) set({ currentStep: currentStep + 1 });
    else set({ isPlaying: false });
  },
  prevStep: () => {
    const { currentStep } = get();
    if (currentStep > 0) set({ currentStep: currentStep - 1 });
  },
  setIsPlaying: (isPlaying) => set({ isPlaying }),
  setSpeed: (speed) => set({ speed }),
  setLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
  reset: () => set({ currentStep: 0, isPlaying: false }),
}));
