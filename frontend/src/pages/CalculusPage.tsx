// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Página de cálculo con las 4 operaciones: differentiate, limit, integrate, definite_integral.
 * Conforme a ME-009 sección 6.3.
 */

import { useState, type FormEvent } from "react";
import { useMutation } from "@tanstack/react-query";

import { ResultPanel } from "../components/ResultPanel";
import { ErrorAlert } from "../components/ErrorAlert";
import {
  differentiateExpression,
  limitExpression,
  integrateExpression,
  definiteIntegralExpression,
} from "../api/calculus";
import type {
  DifferentiateData,
  LimitData,
  IntegrateData,
  DefiniteIntegralData,
} from "../types/api";

// ---------------------------------------------------------------------------
// Tipos y configuración
// ---------------------------------------------------------------------------

type Operation = "differentiate" | "limit" | "integrate" | "definite_integral";
type ResultData =
  | DifferentiateData
  | LimitData
  | IntegrateData
  | DefiniteIntegralData;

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
    description: "Calcula la derivada de una expresión respecto de una variable.",
    placeholder: "Ej. x^3 + 2*x",
  },
  {
    id: "limit",
    label: "Límite",
    description: "Calcula el límite de una expresión cuando la variable tiende a un punto.",
    placeholder: "Ej. sin(x)/x",
  },
  {
    id: "integrate",
    label: "Integral indefinida",
    description: "Calcula la integral indefinida (antiderivada) de una expresión.",
    placeholder: "Ej. x^2",
  },
  {
    id: "definite_integral",
    label: "Integral definida",
    description: "Calcula el área bajo la curva entre dos límites.",
    placeholder: "Ej. x^2",
  },
];

// ---------------------------------------------------------------------------
// Componente principal
// ---------------------------------------------------------------------------

export function CalculusPage() {
  const [operation, setOperation] = useState<Operation>("differentiate");
  const [expression, setExpression] = useState("");
  const [point, setPoint] = useState("0");
  const [direction, setDirection] = useState<"+" | "-" | "+-">("+-");
  const [lower, setLower] = useState("0");
  const [upper, setUpper] = useState("1");

  const mutation = useMutation<ResultData, Error, void>({
    mutationFn: async () => {
      const trimmed = expression.trim();
      if (!trimmed) throw new Error("La expresión no puede estar vacía.");

      switch (operation) {
        case "differentiate":
          return differentiateExpression({ expression: trimmed });
        case "limit":
          return limitExpression({ expression: trimmed, point, direction });
        case "integrate":
          return integrateExpression({ expression: trimmed });
        case "definite_integral":
          return definiteIntegralExpression({
            expression: trimmed,
            lower,
            upper,
          });
      }
    },
  });

  const currentOp = OPERATIONS.find((op) => op.id === operation)!;

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    mutation.mutate();
  }

  function renderExtraFields() {
    if (operation === "limit") {
      return (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Punto (x → ?)
            </label>
            <input
              type="text"
              value={point}
              onChange={(e) => setPoint(e.target.value)}
              placeholder="Ej. 0, oo, -oo"
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
              autoComplete="off"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Dirección
            </label>
            <select
              value={direction}
              onChange={(e) =>
                setDirection(e.target.value as "+" | "-" | "+-")
              }
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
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
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Límite inferior
            </label>
            <input
              type="text"
              value={lower}
              onChange={(e) => setLower(e.target.value)}
              placeholder="Ej. 0, -oo"
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
              autoComplete="off"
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
              placeholder="Ej. 1, oo"
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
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
        <ResultPanel
          title={`Resultado de ${currentOp.label.toLowerCase()}`}
          input={data.input}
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
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3">
        {OPERATIONS.map((op) => (
          <button
            key={op.id}
            onClick={() => {
              setOperation(op.id);
              mutation.reset();
              setExpression("");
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
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Expresión
          </label>
          <input
            type="text"
            value={expression}
            onChange={(e) => setExpression(e.target.value)}
            placeholder={currentOp.placeholder}
            className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
            autoComplete="off"
            spellCheck={false}
          />
        </div>

        {renderExtraFields()}

        <button
          type="submit"
          disabled={mutation.isPending || expression.trim().length === 0}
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