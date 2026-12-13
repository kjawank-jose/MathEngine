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
import { saveHistory } from "../api/history";
import {
  differentiateExpression,
  limitExpression,
  integrateExpression,
  definiteIntegralExpression,
  plotExpression,
} from "../api/calculus";
import type {
  DifferentiateData,
  LimitData,
  IntegrateData,
  DefiniteIntegralData,
  PlotData,
} from "../types/api";

type Operation = "differentiate" | "limit" | "integrate" | "definite_integral";
type ResultData = DifferentiateData | LimitData | IntegrateData | DefiniteIntegralData;

interface OperationConfig {
  id: Operation;
  label: string;
  description: string;
  placeholder: string;
}

const OPERATIONS: OperationConfig[] = [
  {
    id: "differentiate",
    label: "Derivar",
    description: "Calcula la derivada de una expresión.",
    placeholder: "Ej. x^3 + 2*x",
  },
  {
    id: "limit",
    label: "Límite",
    description: "Calcula el límite cuando x tiende a un punto.",
    placeholder: "Ej. sin(x)/x",
  },
  {
    id: "integrate",
    label: "Integral indefinida",
    description: "Calcula la antiderivada.",
    placeholder: "Ej. x^2",
  },
  {
    id: "definite_integral",
    label: "Integral definida",
    description: "Calcula el área bajo la curva.",
    placeholder: "Ej. x^2",
  },
];

export function CalculusPage() {
  const [operation, setOperation] = useState<Operation>("differentiate");
  const [point, setPoint] = useState("0");
  const [direction, setDirection] = useState<"+" | "-" | "+-">("+-");
  const [lower, setLower] = useState("0");
  const [upper, setUpper] = useState("1");
  const [currentExpression, setCurrentExpression] = useState("");
  const [plotData, setPlotData] = useState<PlotData | null>(null);

  const mutation = useMutation<ResultData, Error, string>({
    mutationFn: async (pythonExpression: string) => {
      setCurrentExpression(pythonExpression);
      setPlotData(null);

      if (!pythonExpression.trim()) throw new Error("La expresión no puede estar vacía.");

      switch (operation) {
        case "differentiate":
          return differentiateExpression({ expression: pythonExpression });
        case "limit":
          return limitExpression({ expression: pythonExpression, point, direction });
        case "integrate":
          return integrateExpression({ expression: pythonExpression });
        case "definite_integral":
          return definiteIntegralExpression({ expression: pythonExpression, lower, upper });
      }
    },
  });

  const plotMutation = useMutation<PlotData, Error, void>({
    mutationFn: () => plotExpression({ expression: currentExpression }),
    onSuccess: (data) => setPlotData(data),
  });

  const currentOp = OPERATIONS.find((op) => op.id === operation)!;

  const handleSave = async () => {
    if (!mutation.data) return;
    const data = mutation.data;

    const traceId = crypto.randomUUID();
    let resultStr = "";

    if ("result_latex" in data) resultStr = data.result_latex;
    else resultStr = JSON.stringify(data);

    await saveHistory({
      trace_id: traceId,
      module: "calculus",
      operation: operation,
      input_str: data.input,
      result_str: resultStr,
      steps_json: data.steps,
    });
  };

  function renderExtraFields() {
    if (operation === "limit") {
      return (
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Punto (x → ?)</label>
            <input
              type="text"
              value={point}
              onChange={(e) => setPoint(e.target.value)}
              className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue" // <-- CAMBIO AQUÍ
              autoComplete="off"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Dirección</label>
            <select
              value={direction}
              onChange={(e) => setDirection(e.target.value as any)}
              className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue" // <-- CAMBIO AQUÍ
            >
              <option value="+-">Bilateral (+-)</option>
              <option value="+">Por la derecha (+)</option>
              <option value="-">Por la izquierda (-)</option>
            </select>
          </div>
        </div>
      );
    }
    if (operation === "definite_integral") {
      return (
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Límite inferior</label>
            <input
              type="text"
              value={lower}
              onChange={(e) => setLower(e.target.value)}
              className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue" // <-- CAMBIO AQUÍ
              autoComplete="off"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Límite superior</label>
            <input
              type="text"
              value={upper}
              onChange={(e) => setUpper(e.target.value)}
              className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue" // <-- CAMBIO AQUÍ
              autoComplete="off"
            />
          </div>
        </div>
      );
    }
    return null;
  }

  function renderResult() {
    if (!mutation.data) return null;
    const data = mutation.data;

    if ("result_latex" in data) {
      return (
        <div className="space-y-4">
          <ResultPanel
            title={`Resultado de ${currentOp.label.toLowerCase()}`}
            input={data.input}
            result_latex={data.result_latex}
            exact={data.exact}
            steps={data.steps}
            verification={data.verification}
            onSave={handleSave}
          />

          <button
            onClick={() => plotMutation.mutate()}
            disabled={plotMutation.isPending}
            className="w-full py-3 bg-emerald-600 text-white rounded-lg font-medium hover:bg-emerald-700 transition-colors shadow-sm flex justify-center items-center gap-2"
          >
            {plotMutation.isPending ? "Generando gráfica..." : "📈 Ver Gráfica de la Función"}
          </button>

          {plotMutation.isError && (
            <ErrorAlert error={plotMutation.error} onClose={() => plotMutation.reset()} />
          )}

          {plotData && <GraphViewer data={plotData} title={`Gráfica de ${currentExpression}`} />}
        </div>
      );
    }
    return null;
  }

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3">
        {OPERATIONS.map((op) => (
          <button
            key={op.id}
            onClick={() => {
              setOperation(op.id);
              mutation.reset();
              setPlotData(null);
            }}
            className={`p-4 rounded-lg border text-left transition-colors ${
              operation === op.id
                ? "bg-blue-50 border-boxstone-blue/50 shadow-sm" // <-- COLOR BOXSTONE
                : "bg-white border-gray-200 hover:bg-gray-50"
            }`}
          >
            <div className="font-semibold text-gray-800">{op.label}</div>
            <div className="text-xs text-gray-500 mt-1">{op.description}</div>
          </button>
        ))}
      </div>

      <div className="bg-white rounded-lg border border-gray-200 p-6 space-y-4 shadow-sm">
        <MathEditor
          key={operation}
          label={`Expresión para ${currentOp.label.toLowerCase()}`}
          placeholder={currentOp.placeholder}
          onSubmit={(val) => mutation.mutate(val)}
          isLoading={mutation.isPending}
          buttonText="Calcular"
        />
        {renderExtraFields()}
      </div>

      {mutation.isError && <ErrorAlert error={mutation.error} onClose={() => mutation.reset()} />}
      {renderResult()}
    </div>
  );
}
