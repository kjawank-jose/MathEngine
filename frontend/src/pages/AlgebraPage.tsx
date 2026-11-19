// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Página de álgebra con las 4 operaciones: simplify, factor, expand, solve.
 * Conforme a ME-009 sección 6.2.
 */

import { useState } from "react";
import { useMutation } from "@tanstack/react-query";

import { MathInput } from "../components/MathInput";
import { ResultPanel } from "../components/ResultPanel";
import { ErrorAlert } from "../components/ErrorAlert";
import {
  simplifyExpression,
  factorExpression,
  expandExpression,
  solveEquation,
} from "../api/algebra";
import type {
  SimplifyData,
  FactorData,
  ExpandData,
  SolveData,
} from "../types/api";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

type Operation = "simplify" | "factor" | "expand" | "solve";

type ResultData = SimplifyData | FactorData | ExpandData | SolveData;

interface OperationConfig {
  id: Operation;
  label: string;
  description: string;
  placeholder: string;
}

const OPERATIONS: OperationConfig[] = [
  {
    id: "simplify",
    label: "Simplificar",
    description: "Reduce una expresión algebraica a su forma más simple.",
    placeholder: "Ej. (x^2 - 1) / (x - 1)",
  },
  {
    id: "factor",
    label: "Factorizar",
    description: "Descompone una expresión en factores irreducibles.",
    placeholder: "Ej. x^2 - 5*x + 6",
  },
  {
    id: "expand",
    label: "Expandir",
    description: "Multiplica los factores para obtener la expresión desarrollada.",
    placeholder: "Ej. (x + 1)^3",
  },
  {
    id: "solve",
    label: "Resolver ecuación",
    description: "Encuentra las raíces de una ecuación (debe incluir '=').",
    placeholder: "Ej. x^2 - 5*x + 6 = 0",
  },
];

// ---------------------------------------------------------------------------
// Componente principal
// ---------------------------------------------------------------------------

export function AlgebraPage() {
  const [operation, setOperation] = useState<Operation>("simplify");

  const mutation = useMutation<ResultData, Error, string>({
    mutationFn: (expression: string) => {
      switch (operation) {
        case "simplify":
          return simplifyExpression({ expression });
        case "factor":
          return factorExpression({ expression });
        case "expand":
          return expandExpression({ expression });
        case "solve":
          return solveEquation({ equation: expression });
      }
    },
  });

  const currentOp = OPERATIONS.find((op) => op.id === operation)!;

  function handleSubmit(value: string) {
    mutation.mutate(value);
  }

  function renderResult() {
    if (!mutation.data) return null;

    const data = mutation.data;

    // Si es una ecuación resuelta, ajustamos el formato para ResultPanel
    if (operation === "solve" && "solutions_latex" in data) {
      return (
        <ResultPanel
          title="Resultado de resolución"
          input={data.input}
          result_latex={data.solutions_latex.join(" \\quad \\text{o} \\quad ")}
          exact={data.exact}
          steps={data.steps}
          verification={data.verification}
        />
      );
    }

    // Para simplify, factor y expand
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

      {/* Formulario de entrada */}
      <div className="bg-white rounded-lg border border-gray-200 p-6">
        <MathInput
          key={operation}
          label={`Expresión a ${currentOp.label.toLowerCase()}`}
          placeholder={currentOp.placeholder}
          onSubmit={handleSubmit}
          isLoading={mutation.isPending}
        />
      </div>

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