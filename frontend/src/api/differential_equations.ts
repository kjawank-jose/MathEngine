// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { post } from "../lib/http";
import type { StepData, VerificationData } from "../types/api";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

export interface OdeRequest {
  equation: string;
  function?: string;
  variable?: string;
}

export interface OdeData {
  input: string;
  function: string;
  variable: string;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

// ---------------------------------------------------------------------------
// Funciones
// ---------------------------------------------------------------------------

/**
 * Resuelve una Ecuación Diferencial Ordinaria.
 * POST /api/v1/differential_equations/solve
 */
export function solveOde(request: OdeRequest): Promise<OdeData> {
  return post<OdeData>("/differential_equations/solve", request);
}