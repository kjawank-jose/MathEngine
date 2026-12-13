// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useState, type FormEvent } from "react";
import { useMutation } from "@tanstack/react-query";

import { ResultPanel } from "../components/ResultPanel";
import { ErrorAlert } from "../components/ErrorAlert";
import { saveHistory } from "../api/history";
import { determinantMatrix, inverseMatrix, solveLinearSystem } from "../api/linear_algebra";
import type { DeterminantData, InverseData, SolveSystemData } from "../types/api";

type Operation = "determinant" | "inverse" | "solve_system";
type ResultData = DeterminantData | InverseData | SolveSystemData;

interface OperationConfig {
  id: Operation;
  label: string;
  description: string;
}

const OPERATIONS: OperationConfig[] = [
  {
    id: "determinant",
    label: "Determinante",
    description: "Calcula el determinante de una matriz.",
  },
  { id: "inverse", label: "Inversa", description: "Calcula la inversa de una matriz." },
  { id: "solve_system", label: "Resolver sistema", description: "Resuelve ecuaciones lineales." },
];

function parseMatrix(text: string): (number | string)[][] {
  const lines = text
    .split(/[\n;\/]+/)
    .map((l) => l.trim())
    .filter((l) => l.length > 0);
  return lines.map(
    (line) =>
      line
        .split(/[,\s]+/)
        .map((c) => {
          const n = Number(c);
          return Number.isNaN(n) ? c : n;
        })
        .filter((c) => c !== null) as (number | string)[],
  );
}

export function LinearAlgebraPage() {
  const [operation, setOperation] = useState<Operation>("determinant");

  // Estados iniciales vacíos
  const [matrixText, setMatrixText] = useState("");
  const [equationsText, setEquationsText] = useState("");
  const [variablesText, setVariablesText] = useState("");

  const mutation = useMutation<ResultData, Error, void>({
    mutationFn: async () => {
      if (operation === "determinant")
        return determinantMatrix({ matrix: parseMatrix(matrixText) });
      if (operation === "inverse") return inverseMatrix({ matrix: parseMatrix(matrixText) });

      const equations = equationsText
        .split("\n")
        .map((eq) => eq.trim())
        .filter((eq) => eq.length > 0);
      const variables = variablesText
        .split(",")
        .map((v) => v.trim())
        .filter((v) => v.length > 0);
      return solveLinearSystem({ equations, variables });
    },
  });

  const currentOp = OPERATIONS.find((op) => op.id === operation)!;

  // Verificamos si el campo actual está vacío
  const isInputEmpty =
    operation === "solve_system"
      ? equationsText.trim().length === 0
      : matrixText.trim().length === 0;

  // Función para limpiar todos los campos
  const handleClear = () => {
    setMatrixText("");
    setEquationsText("");
    setVariablesText("");
    mutation.reset();
  };

  const handleSave = async () => {
    if (!mutation.data) return;
    const data = mutation.data;

    const traceId = crypto.randomUUID();
    let inputStr = "";
    let resultStr = "";

    if (operation === "solve_system" && "solutions" in data) {
      inputStr = data.input.join(", ");
      resultStr = Object.entries(data.solutions)
        .map(([k, v]) => `${k} = ${v}`)
        .join(", ");
    } else if ("result_latex" in data) {
      inputStr = JSON.stringify(data.input);
      resultStr = data.result_latex;
    }

    await saveHistory({
      trace_id: traceId,
      module: "linear_algebra",
      operation: operation,
      input_str: inputStr,
      result_str: resultStr,
      steps_json: data.steps,
    });
  };

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    mutation.mutate();
  }

  function renderMatrixField() {
    if (operation === "determinant" || operation === "inverse") {
      return (
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Matriz</label>
          <textarea
            value={matrixText}
            onChange={(e) => setMatrixText(e.target.value)}
            rows={4}
            className="w-full px-4 py-3 min-h-[100px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
            placeholder={"Ejemplo:\n1, 2\n3, 4"}
            spellCheck={false}
          />
          <p className="text-xs text-gray-500 mt-1">Separa las filas con Enter o /</p>
        </div>
      );
    }
    return null;
  }

  function renderSystemFields() {
    if (operation !== "solve_system") return null;
    return (
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="md:col-span-2">
          <label className="block text-sm font-medium text-gray-700 mb-1">Ecuaciones</label>
          <textarea
            value={equationsText}
            onChange={(e) => setEquationsText(e.target.value)}
            rows={4}
            className="w-full px-4 py-3 min-h-[100px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
            placeholder={"Ejemplo:\nx + y = 3\nx - y = 1"}
            spellCheck={false}
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Variables</label>
          <input
            type="text"
            value={variablesText}
            onChange={(e) => setVariablesText(e.target.value)}
            className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
            placeholder="Ej: x, y"
            autoComplete="off"
            spellCheck={false}
          />
        </div>
      </div>
    );
  }

  function renderResult() {
    if (!mutation.data) return null;
    const data = mutation.data;

    if (operation === "solve_system" && "solutions" in data) {
      const solutionsLatex = Object.entries(data.solutions)
        .map(([v, val]) => `${v} = ${val}`)
        .join(" \\quad ");
      return (
        <ResultPanel
          title="Sistema resuelto"
          input={data.input.join(" \\quad ")}
          result_latex={solutionsLatex}
          exact={data.exact}
          steps={data.steps}
          verification={data.verification}
          onSave={handleSave}
        />
      );
    }

    if ("result_latex" in data) {
      return (
        <ResultPanel
          title={`Resultado de ${currentOp.label.toLowerCase()}`}
          input={JSON.stringify(data.input)}
          result_latex={data.result_latex}
          exact={data.exact}
          steps={data.steps}
          verification={data.verification}
          onSave={handleSave}
        />
      );
    }
    return null;
  }

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        {OPERATIONS.map((op) => (
          <button
            key={op.id}
            onClick={() => {
              setOperation(op.id);
              handleClear();
            }}
            className={`p-4 rounded-lg border text-left transition-colors ${
              operation === op.id
                ? "bg-blue-50 border-boxstone-blue/50"
                : "bg-white border-gray-200 hover:bg-gray-50"
            }`}
          >
            <div className="font-semibold text-gray-800">{op.label}</div>
            <div className="text-xs text-gray-500 mt-1">{op.description}</div>
          </button>
        ))}
      </div>

      <form
        onSubmit={handleSubmit}
        className="bg-white rounded-lg border border-gray-200 p-4 sm:p-6 space-y-4 shadow-sm"
      >
        {renderMatrixField()}
        {renderSystemFields()}

        {/* Contenedor de botones (Calcular y Limpiar) */}
        <div className="flex flex-col sm:flex-row gap-3 pt-4 border-t border-gray-100">
          <button
            type="submit"
            disabled={mutation.isPending || isInputEmpty}
            // Usamos condicionales directos para forzar el color gris cuando está vacío
            className={`w-full sm:w-auto px-6 py-3.5 min-h-[44px] rounded-lg font-medium transition-colors ${
              mutation.isPending || isInputEmpty
                ? "bg-gray-200 text-gray-400 border border-gray-300 cursor-not-allowed"
                : "bg-boxstone-blue text-white hover:bg-boxstone-dark shadow-sm"
            }`}
          >
            {mutation.isPending ? "Calculando..." : "Calcular"}
          </button>

          <button
            type="button"
            onClick={handleClear}
            disabled={mutation.isPending || (matrixText === "" && equationsText === "")}
            className="w-full sm:w-auto px-6 py-3.5 min-h-[44px] bg-gray-200 text-gray-700 rounded-lg font-medium hover:bg-gray-300 disabled:bg-gray-100 disabled:text-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            Limpiar
          </button>
        </div>
      </form>

      {mutation.isError && <ErrorAlert error={mutation.error} onClose={() => mutation.reset()} />}
      {renderResult()}
    </div>
  );
}
