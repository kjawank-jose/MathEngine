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
import { GraphViewer } from "../components/GraphViewer";
import { laplaceTransform, fourierTransform, fourierSeries } from "../api/transforms";
import { plotExpression } from "../api/calculus";
import { saveHistory } from "../api/history";
import type { LaplaceData, FourierData, FourierSeriesData } from "../api/transforms";
import type { PlotData } from "../types/api";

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

  const [nTerms, setNTerms] = useState(5);

  const [originalPlot, setOriginalPlot] = useState<PlotData | null>(null);
  const [seriesPlot, setSeriesPlot] = useState<PlotData | null>(null);

  const mutation = useMutation<AnyData, Error, string>({
    mutationFn: (expression: string) => {
      if (!expression.trim()) throw new Error("La expresión no puede estar vacía.");

      setOriginalPlot(null);
      setSeriesPlot(null);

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

      return fourierSeries({
        expression,
        variable: timeVar,
        lower,
        upper,
        n_terms: nTerms,
      });
    },
  });

  const plotMutation = useMutation({
    mutationFn: async () => {
      if (type !== "fourier_series" || !mutation.data) return;

      const data = mutation.data as FourierSeriesData;
      const range = 3 * Math.PI;

      const orig = await plotExpression({
        expression: data.input,
        variable: data.variable,
        min_x: -range,
        max_x: range,
        is_periodic: true,
        period_start: -Math.PI,
        period_end: Math.PI,
      });
      setOriginalPlot(orig);

      try {
        const series = await plotExpression({
          expression: data.result,
          variable: data.variable,
          min_x: -range,
          max_x: range,
        });
        setSeriesPlot(series);
      } catch (error) {
        console.error("Error al graficar la serie:", error);
        setSeriesPlot(null);
        throw error;
      }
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
        <div className="space-y-4">
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Variable</label>
              <input
                type="text"
                value={timeVar}
                onChange={(e) => setTimeVar(e.target.value)}
                maxLength={1}
                className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Límite inferior
              </label>
              <input
                type="text"
                value={lower}
                onChange={(e) => setLower(e.target.value)}
                className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Límite superior
              </label>
              <input
                type="text"
                value={upper}
                onChange={(e) => setUpper(e.target.value)}
                className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
              />
            </div>
          </div>

          <div className="bg-gray-50 p-4 rounded-lg border border-gray-200">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Número de términos de la serie:{" "}
              <span className="font-bold text-boxstone-blue">{nTerms}</span>
            </label>
            <input
              type="range"
              min="1"
              max="20"
              value={nTerms}
              onChange={(e) => setNTerms(Number(e.target.value))}
              className="w-full h-3 bg-blue-200 rounded-lg appearance-none cursor-pointer accent-boxstone-blue"
            />
            <div className="flex justify-between text-xs text-gray-500 mt-1">
              <span>1</span>
              <span>20</span>
            </div>
          </div>
        </div>
      );
    }

    return (
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            {mode === "inverse" ? "Variable de frecuencia" : "Variable de tiempo"}
          </label>
          <input
            type="text"
            value={timeVar}
            onChange={(e) => setTimeVar(e.target.value)}
            maxLength={1}
            className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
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
            className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
          />
        </div>
      </div>
    );
  }

  function renderResult() {
    if (!mutation.data) return null;
    const data = mutation.data;

    return (
      <div className="space-y-4">
        <ResultPanel
          title={TABS.find((t) => t.id === type)?.label || "Resultado"}
          input={data.input}
          result_latex={data.result_latex}
          exact={data.exact}
          steps={data.steps}
          verification={data.verification}
          onSave={handleSave}
        />

        {type === "fourier_series" && (
          <button
            onClick={() => plotMutation.mutate()}
            disabled={plotMutation.isPending}
            className="w-full py-3.5 min-h-[44px] bg-boxstone-green text-white rounded-lg font-medium hover:bg-green-800 transition-colors shadow-sm flex justify-center items-center gap-2"
          >
            {plotMutation.isPending
              ? "Generando gráfica..."
              : "📈 Ver Gráfica Original vs Serie de Fourier"}
          </button>
        )}

        {plotMutation.isError && (
          <ErrorAlert error={plotMutation.error} onClose={() => plotMutation.reset()} />
        )}

        {originalPlot && seriesPlot && (
          <GraphViewer
            data={originalPlot}
            secondaryData={seriesPlot}
            title="Comparación: Función Original vs. Serie de Fourier"
            primaryName="Función Original"
            secondaryName={`Serie Truncada (${nTerms} términos)`}
          />
        )}
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        {TABS.map((t) => (
          <button
            key={t.id}
            onClick={() => {
              setType(t.id);
              mutation.reset();
              setOriginalPlot(null);
              setSeriesPlot(null);
            }}
            className={`p-4 rounded-lg border text-left transition-colors ${
              type === t.id
                ? "bg-blue-50 border-boxstone-blue/50 shadow-sm"
                : "bg-white border-gray-200 hover:bg-gray-50"
            }`}
          >
            <div className="font-semibold text-gray-800">{t.label}</div>
            <div className="text-xs text-gray-500 mt-1 font-mono">{t.desc}</div>
          </button>
        ))}
      </div>

      <div className="bg-white rounded-lg border border-gray-200 p-4 sm:p-6 space-y-4 shadow-sm">
        {(type === "laplace" || type === "fourier") && (
          <div className="flex flex-col sm:flex-row gap-2 mb-4">
            <button
              onClick={() => {
                setMode("direct");
                mutation.reset();
              }}
              className={`flex-1 py-3 min-h-[44px] rounded-lg text-sm font-medium border transition-colors ${
                mode === "direct"
                  ? "bg-blue-50 border-boxstone-blue/50 text-boxstone-blue"
                  : "bg-white border-gray-200 text-gray-600 hover:bg-gray-50"
              }`}
            >
              Transformada Directa
            </button>
            <button
              onClick={() => {
                setMode("inverse");
                mutation.reset();
              }}
              className={`flex-1 py-3 min-h-[44px] rounded-lg text-sm font-medium border transition-colors ${
                mode === "inverse"
                  ? "bg-blue-50 border-boxstone-blue/50 text-boxstone-blue"
                  : "bg-white border-gray-200 text-gray-600 hover:bg-gray-50"
              }`}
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
      {renderResult()}
    </div>
  );
}
