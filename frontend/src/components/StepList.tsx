// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Componente para mostrar la lista de pasos de resolución.
 * Conforme a ME-009 sección 8.2.
 */

import type { StepData } from "../types/api";
import { MathRender } from "./MathRender";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

interface StepListProps {
  steps: StepData[];
  /** Título opcional de la sección. */
  title?: string;
}

// ---------------------------------------------------------------------------
// Componente
// ---------------------------------------------------------------------------

export function StepList({
  steps,
  title = "Procedimiento paso a paso",
}: StepListProps) {
  if (!steps || steps.length === 0) {
    return null;
  }

  return (
    <div className="bg-white rounded-lg border border-gray-200 p-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-4">{title}</h3>
      <ol className="space-y-4">
        {steps.map((step) => (
          <li key={step.index} className="flex gap-4">
            <span className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-100 text-blue-700 font-semibold flex items-center justify-center text-sm">
              {step.index}
            </span>
            <div className="flex-1">
              <p className="text-gray-700 text-sm">{step.description}</p>
              <div className="mt-1 text-gray-900">
                <MathRender latex={step.expression} />
              </div>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}