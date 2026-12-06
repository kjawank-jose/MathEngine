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
import { laplaceTransform, fourierTransform, fourierSeries } from "../api/transforms";
import { saveHistory } from "../api/history";
import type { LaplaceData, FourierData, FourierSeriesData } from "../api/transforms";

type TransformType = "laplace" | "fourier" | "fourier_series";
type AnyData = LaplaceData | FourierData | FourierSeriesData;

const TABS: { id: TransformType; label: string; desc: string }[] = [
  { id: "laplace", label: "Laplace", desc: "L{f(t)} = F(s)" },
  { id: "fourier", label: "Fourier", desc: "F{f(t)} = F(s)" },
  { id: "fourier_series", label: "Serie de Fourier", desc: "f(x) ≈ ∑(aₙcos + bₙsin)" },
];

export function TransformsPage() {
  const [type, setType] = useState<TransformType>("laplace");
  const [mode, setMode] = useState<"direct" | "inverse">("direct");
  const [timeVar, setTimeVar] = useState("t");
  const [freqVar, setFreqVar] = useState("s");
  const [lower, setLower] = useState("-pi");
  const [upper, setUpper] = useState("pi");

  const mutation = useMutation<AnyData, Error, string>({
    mutationFn: (expression: string) => {
      if (!expression.trim()) throw new Error("La expresión no puede estar vacía.");

      if (type === "laplace") {
        return laplaceTransform({
          expression,
          time_variable: timeVar,
          freq_variable: freqVar,
          inverse: mode === "inverse",
        });
      }
      if (type === "fourier") {
        return fourierTransform({
          expression,
          time_variable: timeVar,
          freq_variable: freqVar,
          inverse: mode === "inverse",
        });
      }
      // fourier_series
      return fourierSeries({
        expression,
        variable: timeVar,
        lower,
        upper,
      });
    },
  });

  const handleSave = async () => {
    if (!mutation.data) return;
    const data = mutation.data;

    await saveHistory({
      trace_id: crypto.randomUUID(),
      module: "transforms",
      operation: type,
      input_str: data.input,
      result_str: data.result_latex,
      steps_json: data.steps,
    });
  };

  function renderInputFields() {
    if (type === "fourier_series") {
      return (
        <div className="grid grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Variable</label>
            <input
              type="text"
              value={timeVar}
              onChange={(e) => setTimeVar(e.target.value)}
              maxLength={1}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Límite inferior</label>
            <input
              type="text"
              value={lower}
              onChange={(e) => setLower(e.target.value)}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Límite superior</label>
            <input
              type="text"
              value={upper}
              onChange={(e) => setUpper(e.target.value)}
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono"
            />
          </div>
        </div>
      );
    }

    return (
      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            {mode === "inverse" ? "Variable de frecuencia" : "Variable de tiempo"}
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
            {mode === "inverse" ? "Variable de tiempo" : "Variable de frecuencia"}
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
    );
  }

  return (
    <div className="space-y-6">
      {/* Selector de Transformada */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        {TABS.map((t) => (
          <button
            key={t.id}
            onClick={() => {
              setType(t.id);
              mutation.reset();
            }}
            className={`p-4 rounded-lg border text-left transition-colors ${
              type === t.id
                ? "bg-blue-50 border-blue-300"
                : "bg-white border-gray-200 hover:bg-gray-50"
            }`}
          >
            <div className="font-semibold text-gray-800">{t.label}</div>
            <div className="text-xs text-gray-500 mt-1 font-mono">{t.desc}</div>
          </button>
        ))}
      </div>

      <div className="bg-white rounded-lg border border-gray-200 p-6 space-y-4 shadow-sm">
        {/* Selector Directa/Inversa (solo para Laplace y Fourier) */}
        {(type === "laplace" || type === "fourier") && (
          <div className="flex gap-2 mb-4">
            <button
              onClick={() => {
                setMode("direct");
                mutation.reset();
              }}
              className={`flex-1 py-2 rounded-lg text-sm font-medium border ${mode === "direct" ? "bg-blue-100 border-blue-300 text-blue-800" : "bg-white border-gray-200 text-gray-600"}`}
            >
              Transformada Directa
            </button>
            <button
              onClick={() => {
                setMode("inverse");
                mutation.reset();
              }}
              className={`flex-1 py-2 rounded-lg text-sm font-medium border ${mode === "inverse" ? "bg-blue-100 border-blue-300 text-blue-800" : "bg-white border-gray-200 text-gray-600"}`}
            >
              Transformada Inversa
            </button>
          </div>
        )}

        {renderInputFields()}

        <MathEditor
          key={`${type}-${mode}`}
          label="Expresión"
          placeholder={
            type === "fourier_series"
              ? "Ej. x^2"
              : mode === "direct"
                ? "Ej. exp(-2*t)"
                : "Ej. 1/(s^2 + 1)"
          }
          onSubmit={(val) => mutation.mutate(val)}
          isLoading={mutation.isPending}
          buttonText="Calcular"
        />
      </div>

      {mutation.isError && <ErrorAlert error={mutation.error} onClose={() => mutation.reset()} />}

      {mutation.data && (
        <ResultPanel
          title={TABS.find((t) => t.id === type)?.label || "Resultado"}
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
