// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useState } from "react";
import { useMutation } from "@tanstack/react-query";

import { MathEditor } from "../components/MathEditor";
import { ResultPanel } from "../components/ResultPanel";
import { ErrorAlert } from "../components/ErrorAlert";
import { laplaceTransform } from "../api/transforms";
import { saveHistory } from "../api/history";
import type { LaplaceData } from "../api/transforms";

type Mode = "direct" | "inverse";

export function TransformsPage() {
  const [mode, setMode] = useState<Mode>("direct");
  const [timeVar, setTimeVar] = useState("t");
  const [freqVar, setFreqVar] = useState("s");

  const mutation = useMutation<LaplaceData, Error, string>({
    mutationFn: (expression: string) => {
      if (!expression.trim()) throw new Error("La expresión no puede estar vacía.");
      return laplaceTransform({
        expression,
        time_variable: timeVar,
        freq_variable: freqVar,
        inverse: mode === "inverse",
      });
    },
  });

  const handleSave = async () => {
    if (!mutation.data) return;
    const data = mutation.data;
    
    const traceId = crypto.randomUUID();

    await saveHistory({
      trace_id: traceId,
      module: "transforms",
      operation: mode === "inverse" ? "inverse_laplace" : "laplace",
      input_str: data.input,
      result_str: data.result_latex,
      steps_json: data.steps,
    });
  };

  return (
    <div className="space-y-6">
      {/* Selector de modo */}
      <div className="grid grid-cols-2 gap-3">
        <button
          onClick={() => { setMode("direct"); mutation.reset(); }}
          className={`p-4 rounded-lg border text-left transition-colors ${
            mode === "direct"
              ? "bg-blue-50 border-blue-300"
              : "bg-white border-gray-200 hover:bg-gray-50"
          }`}
        >
          <div className="font-semibold text-gray-800">Transformada Directa</div>
          <div className="text-xs text-gray-500 mt-1">L&#123;f(t)&#125; = F(s)</div>
        </button>
        <button
          onClick={() => { setMode("inverse"); mutation.reset(); }}
          className={`p-4 rounded-lg border text-left transition-colors ${
            mode === "inverse"
              ? "bg-blue-50 border-blue-300"
              : "bg-white border-gray-200 hover:bg-gray-50"
          }`}
        >
          <div className="font-semibold text-gray-800">Transformada Inversa</div>
          <div className="text-xs text-gray-500 mt-1">L⁻¹&#123;F(s)&#125; = f(t)</div>
        </button>
      </div>

      <div className="bg-white rounded-lg border border-gray-200 p-6 space-y-4 shadow-sm">
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Variable de tiempo
            </label>
            <input
              type="text"
              value={timeVar}
              onChange={(e) => setTimeVar(e.target.value)}
              maxLength={1}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Variable de frecuencia
            </label>
            <input
              type="text"
              value={freqVar}
              onChange={(e) => setFreqVar(e.target.value)}
              maxLength={1}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono"
            />
          </div>
        </div>

        <MathEditor
          label={mode === "direct" ? "Función f(t)" : "Función F(s)"}
          placeholder={mode === "direct" ? "Ej. exp(-2*t)" : "Ej. 1/(s^2 + 1)"}
          onSubmit={(val) => mutation.mutate(val)}
          isLoading={mutation.isPending}
          buttonText={mode === "direct" ? "Calcular L{f(t)}" : "Calcular L⁻¹{F(s)}"}
        />
      </div>

      {mutation.isError && <ErrorAlert error={mutation.error} onClose={() => mutation.reset()} />}

      {mutation.data && (
        <ResultPanel
          title={mode === "direct" ? "Transformada Directa" : "Transformada Inversa"}
          input={mutation.data.input}
          result_latex={mutation.data.result_latex}
          exact={mutation.data.exact}
          steps={mutation.data.steps}
          verification={mutation.data.verification}
          onSave={handleSave}
        />
      )}
    </div>
  );
}