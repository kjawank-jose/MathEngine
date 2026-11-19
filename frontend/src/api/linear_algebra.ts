// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Funciones de llamada a los endpoints del módulo de álgebra lineal.
 * Conforme a ME-009 sección 6.4.
 */

import { post } from "../lib/http";
import type {
  DeterminantData,
  InverseData,
  SolveSystemData,
} from "../types/api";

// ---------------------------------------------------------------------------
// Solicitudes
// ---------------------------------------------------------------------------

export interface DeterminantRequest {
  matrix: (number | string)[][];
}

export interface InverseRequest {
  matrix: (number | string)[][];
}

export interface SolveSystemRequest {
  equations: string[];
  variables: string[];
}

// ---------------------------------------------------------------------------
// Funciones
// ---------------------------------------------------------------------------

/**
 * Calcula el determinante de una matriz.
 * POST /api/v1/linear_algebra/determinant
 */
export function determinantMatrix(
  request: DeterminantRequest,
): Promise<DeterminantData> {
  return post<DeterminantData>("/linear_algebra/determinant", request);
}

/**
 * Calcula la inversa de una matriz.
 * POST /api/v1/linear_algebra/inverse
 */
export function inverseMatrix(
  request: InverseRequest,
): Promise<InverseData> {
  return post<InverseData>("/linear_algebra/inverse", request);
}

/**
 * Resuelve un sistema de ecuaciones lineales.
 * POST /api/v1/linear_algebra/solve_system
 */
export function solveLinearSystem(
  request: SolveSystemRequest,
): Promise<SolveSystemData> {
  return post<SolveSystemData>("/linear_algebra/solve_system", request);
}