import { useVisualizerStore } from "@/store/visualizer";
import { generateSteps, parseCode } from "@/lib/api";

export function useVisualize() {
  const { code, language, setSteps, setLoading, setError } = useVisualizerStore();

  async function visualize(algoHint?: string) {
    if (!code.trim()) return;
    setLoading(true);
    setError(null);
    try {
      const data = await generateSteps(code, language, algoHint);
      setSteps(data.steps, data.algorithm);
    } catch (e: any) {
      setError(e?.message ?? "Failed to generate steps. Check backend.");
    } finally {
      setLoading(false);
    }
  }

  async function analyze() {
    if (!code.trim()) return null;
    try {
      return await parseCode(code, language);
    } catch {
      return null;
    }
  }

  return { visualize, analyze };
}
