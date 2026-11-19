// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Componente para mostrar el resultado de la verificación de un cálculo.
 * Conforme a ME-009 sección 8.3 y ME-010 sección 8.
 */

import type { VerificationData } from "../types/api";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

interface VerificationBadgeProps {
  verification: VerificationData;
}

// ---------------------------------------------------------------------------
// Componente
// ---------------------------------------------------------------------------

export function VerificationBadge({ verification }: VerificationBadgeProps) {
  const { passed, method, details } = verification;

  const badgeClasses = passed
    ? "bg-green-50 text-green-800 border-green-200"
    : "bg-yellow-50 text-yellow-800 border-yellow-200";

  const icon = passed ? "✓" : "!";

  const methodLabel: Record<string, string> = {
    substitution: "Sustitución",
    differentiate: "Derivación",
    integrate: "Integración",
    factor: "Factorización",
    expand: "Expansión",
    multiply: "Multiplicación",
    alternative: "Método alternativo",
    numeric: "Evaluación numérica",
    antiderivative: "Primitiva",
    trivial: "Trivial",
  };

  return (
    <div
      className={`inline-flex items-center gap-2 px-3 py-1.5 rounded-md border text-sm ${badgeClasses}`}
      title={details ?? undefined}
    >
      <span className="font-bold">{icon}</span>
      <span>
        {passed ? "Verificado" : "No verificado"} ·{" "}
        {methodLabel[method] ?? method}
      </span>
    </div>
  );
}