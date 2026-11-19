// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Funciones de llamada a los endpoints del módulo de álgebra.
 * Conforme a ME-009 sección 6.2.
 */

import { post } from "../lib/http";
import type {
  SimplifyData,
  FactorData,
  ExpandData,
  SolveData,
} from "../types/api";

// ---------------------------------------------------------------------------
// Solicitudes
// ---------------------------------------------------------------------------

export interface SimplifyRequest {
  expression: string;
  variable?: string;
}

export interface FactorRequest {
  expression: string;
  variable?: string;
}

export interface ExpandRequest {
  expression: string;
  variable?: string;
}

export interface SolveRequest {
  equation: string;
  variable?: string;
}

// ---------------------------------------------------------------------------
// Funciones
// ---------------------------------------------------------------------------

/**
 * Simplifica una expresión algebraica.
 * POST /api/v1/algebra/simplify
 */
export function simplifyExpression(
  request: SimplifyRequest,
): Promise<SimplifyData> {
  return post<SimplifyData>("/algebra/simplify", request);
}

/**
 * Factoriza una expresión algebraica.
 * POST /api/v1/algebra/factor
 */
export function factorExpression(
  request: FactorRequest,
): Promise<FactorData> {
  return post<FactorData>("/algebra/factor", request);
}

/**
 * Expande una expresión algebraica.
 * POST /api/v1/algebra/expand
 */
export function expandExpression(
  request: ExpandRequest,
): Promise<ExpandData> {
  return post<ExpandData>("/algebra/expand", request);
}

/**
 * Resuelve una ecuación algebraica.
 * POST /api/v1/algebra/solve
 */
export function solveEquation(request: SolveRequest): Promise<SolveData> {
  return post<SolveData>("/algebra/solve", request);
}