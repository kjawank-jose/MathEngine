// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import type { StepData } from "../types/api";
import { MathRender } from "./MathRender";

interface StepListProps {
  steps: StepData[];
  title?: string;
}

export function StepList({ steps, title = "Procedimiento paso a paso" }: StepListProps) {
  if (!steps || steps.length === 0) {
    return null;
  }

  return (
    // Redujimos p-6 a p-4 en móvil
    <div className="bg-white rounded-lg border border-gray-200 p-4 sm:p-6 shadow-sm">
      <h3 className="text-base sm:text-lg font-semibold text-gray-800 mb-3 sm:mb-4">{title}</h3>
      <ol className="space-y-3 sm:space-y-4">
        {steps.map((step) => (
          <li key={step.index} className="flex gap-3 sm:gap-4">
            <span className="flex-shrink-0 w-7 h-7 sm:w-8 sm:h-8 rounded-full bg-blue-100 text-blue-700 font-semibold flex items-center justify-center text-xs sm:text-sm">
              {step.index}
            </span>
            <div className="flex-1 min-w-0">
              <p className="text-gray-700 text-xs sm:text-sm leading-relaxed">{step.description}</p>
              {/* Añadimos overflow-x-auto para que las fórmulas largas se puedan deslizar */}
              <div className="mt-1.5 text-sm sm:text-base text-gray-900 overflow-x-auto pb-1">
                <MathRender latex={step.expression} />
              </div>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}
