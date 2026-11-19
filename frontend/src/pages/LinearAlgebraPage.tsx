// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Página de álgebra lineal con las 3 operaciones: determinant, inverse, solve_system.
 * Conforme a ME-009 sección 6.4.
 */

import { useState, type FormEvent } from "react";
import { useMutation } from "@tanstack/react-query";

import { ResultPanel } from "../components/ResultPanel";
import { ErrorAlert } from "../components/ErrorAlert";
import {
  determinantMatrix,
  inverseMatrix,
  solveLinearSystem,
} from "../api/linear_algebra";
import type {
  DeterminantData,
  InverseData,
  SolveSystemData,
} from "../types/api";

// ---------------------------------------------------------------------------
// Tipos y configuración
// ---------------------------------------------------------------------------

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
    description: "Calcula el determinante de una matriz cuadrada.",
  },
  {
    id: "inverse",
    label: "Inversa",
    description: "Calcula la inversa de una matriz cuadrada no singular.",
  },
  {
    id: "solve_system",
    label: "Resolver sistema",
    description: "Resuelve un sistema de ecuaciones lineales.",
  },
];

// ---------------------------------------------------------------------------
// Utilidad para parsear matriz desde texto
// ---------------------------------------------------------------------------

function parseMatrix(text: string): (number | string)[][] {
  const lines = text
    .split("\n")
    .map((line) => line.trim())
    .filter((line) => line.length > 0);

  return lines.map((line) => {
    return line.split(/[,\s]+/).map((cell) => {
      const trimmed = cell.trim();
      const num = Number(trimmed);
      return Number.isNaN(num) ? trimmed : num;
    });
  });
}

// ---------------------------------------------------------------------------
// Componente principal
// ---------------------------------------------------------------------------

export function LinearAlgebraPage() {
  const [operation, setOperation] = useState<Operation>("determinant");
  const [matrixText, setMatrixText] = useState("1, 2\n3, 4");
  const [equationsText, setEquationsText] = useState("x + y = 3\nx - y = 1");
  const [variablesText, setVariablesText] = useState("x, y");

  const mutation = useMutation<ResultData, Error, void>({
    mutationFn: async () => {
      if (operation === "determinant") {
        const matrix = parseMatrix(matrixText);
        return determinantMatrix({ matrix });
      }
      if (operation === "inverse") {
        const matrix = parseMatrix(matrixText);
        return inverseMatrix({ matrix });
      }

      // solve_system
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

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    mutation.mutate();
  }

  function renderMatrixField() {
    if (operation === "determinant" || operation === "inverse") {
      return (
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Matriz (una fila por línea, elementos separados por comas)
          </label>
          <textarea
            value={matrixText}
            onChange={(e) => setMatrixText(e.target.value)}
            rows={4}
            className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
            spellCheck={false}
          />
          <p className="text-xs text-gray-500 mt-1">
            Ejemplo: <code>1, 2</code> en una línea y <code>3, 4</code> en la
            siguiente.
          </p>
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
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Ecuaciones (una por línea, con el signo =)
          </label>
          <textarea
            value={equationsText}
            onChange={(e) => setEquationsText(e.target.value)}
            rows={4}
            className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
            spellCheck={false}
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Variables (separadas por coma)
          </label>
          <input
            type="text"
            value={variablesText}
            onChange={(e) => setVariablesText(e.target.value)}
            className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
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
        .map(([variable, value]) => `${variable} = ${value}`)
        .join(" \\quad ");
      return (
        <ResultPanel
          title="Sistema resuelto"
          input={data.input.join(" \\quad ")}
          result_latex={solutionsLatex}
          exact={data.exact}
          steps={data.steps}
          verification={data.verification}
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
        />
      );
    }

    return null;
  }

  return (
    <div className="space-y-6">
      {/* Selector de operación */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        {OPERATIONS.map((op) => (
          <button
            key={op.id}
            onClick={() => {
              setOperation(op.id);
              mutation.reset();
            }}
            className={`p-4 rounded-lg border text-left transition-colors ${
              operation === op.id
                ? "bg-blue-50 border-blue-300"
                : "bg-white border-gray-200 hover:bg-gray-50"
            }`}
          >
            <div className="font-semibold text-gray-800">{op.label}</div>
            <div className="text-xs text-gray-500 mt-1">{op.description}</div>
          </button>
        ))}
      </div>

      {/* Formulario */}
      <form
        onSubmit={handleSubmit}
        className="bg-white rounded-lg border border-gray-200 p-6 space-y-4"
      >
        {renderMatrixField()}
        {renderSystemFields()}

        <button
          type="submit"
          disabled={mutation.isPending}
          className="px-5 py-2.5 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-blue-300 disabled:cursor-not-allowed transition-colors"
        >
          {mutation.isPending ? "Calculando..." : "Calcular"}
        </button>
      </form>

      {/* Error */}
      {mutation.isError && (
        <ErrorAlert
          error={mutation.error}
          onClose={() => mutation.reset()}
        />
      )}

      {/* Resultado */}
      {renderResult()}
    </div>
  );
}