// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Panel de presentación de resultados de MathEngine.
 * Conforme a ME-009 sección 8.
 */

import type { StepData, VerificationData } from "../types/api";
import { MathRender } from "./MathRender";
import { StepList } from "./StepList";
import { VerificationBadge } from "./VerificationBadge";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

interface ResultPanelProps {
  /** Título del panel (ej. "Resultado de simplificación"). */
  title: string;
  /** Expresión original. */
  input: string;
  /** Resultado en formato LaTeX. */
  result_latex: string;
  /** Indica si el resultado es exacto o aproximado. */
  exact: boolean;
  /** Pasos de resolución (opcional). */
  steps?: StepData[];
  /** Resultado de la verificación. */
  verification: VerificationData;
}

// ---------------------------------------------------------------------------
// Componente
// ---------------------------------------------------------------------------

export function ResultPanel({
  title,
  input,
  result_latex,
  exact,
  steps = [],
  verification,
}: ResultPanelProps) {
  return (
    <div className="space-y-4">
      {/* Cabecera del resultado */}
      <div className="bg-white rounded-lg border border-gray-200 p-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-xl font-semibold text-gray-800">{title}</h2>
          <span
            className={`text-xs px-2 py-1 rounded-full ${
              exact
                ? "bg-blue-100 text-blue-800"
                : "bg-orange-100 text-orange-800"
            }`}
          >
            {exact ? "Exacto" : "Aproximado"}
          </span>
        </div>

        {/* Expresión original */}
        <div className="mb-4">
          <p className="text-sm text-gray-500 mb-1">Expresión original</p>
          <div className="bg-gray-50 rounded p-3 text-gray-800">
            <MathRender latex={input} />
          </div>
        </div>

        {/* Resultado principal */}
        <div>
          <p className="text-sm text-gray-500 mb-1">Resultado</p>
          <div className="bg-blue-50 rounded p-4 text-blue-900 text-lg">
            <MathRender latex={result_latex} displayMode />
          </div>
        </div>

        {/* Verificación */}
        <div className="mt-4">
          <VerificationBadge verification={verification} />
        </div>
      </div>

      {/* Pasos de resolución */}
      {steps.length > 0 && <StepList steps={steps} />}
    </div>
  );
}