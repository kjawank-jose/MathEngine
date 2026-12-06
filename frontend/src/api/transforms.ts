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

export interface LaplaceRequest {
  expression: string;
  time_variable?: string;
  freq_variable?: string;
  inverse?: boolean;
}

export interface LaplaceData {
  input: string;
  time_variable: string;
  freq_variable: string;
  inverse: boolean;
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
 * Calcula la Transformada de Laplace (directa o inversa).
 * POST /api/v1/transforms/laplace
 */
export function laplaceTransform(request: LaplaceRequest): Promise<LaplaceData> {
  return post<LaplaceData>("/transforms/laplace", request);
}