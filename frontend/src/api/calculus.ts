// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Funciones de llamada a los endpoints del módulo de cálculo.
 * Conforme a ME-009 sección 6.3.
 */

import { post } from "../lib/http";
import type {
  DifferentiateData,
  LimitData,
  IntegrateData,
  DefiniteIntegralData,
  PlotData,
} from "../types/api";

// ---------------------------------------------------------------------------
// Solicitudes
// ---------------------------------------------------------------------------

export interface DifferentiateRequest {
  expression: string;
  variable?: string;
  order?: number;
}

export interface LimitRequest {
  expression: string;
  variable?: string;
  point?: string;
  direction?: "+" | "-" | "+-";
}

export interface IntegrateRequest {
  expression: string;
  variable?: string;
}

export interface DefiniteIntegralRequest {
  expression: string;
  variable?: string;
  lower?: string;
  upper?: string;
}

// ---------------------------------------------------------------------------
// Funciones
// ---------------------------------------------------------------------------

/**
 * Deriva una expresión.
 * POST /api/v1/calculus/differentiate
 */
export function differentiateExpression(request: DifferentiateRequest): Promise<DifferentiateData> {
  return post<DifferentiateData>("/calculus/differentiate", request);
}

/**
 * Calcula un límite.
 * POST /api/v1/calculus/limit
 */
export function limitExpression(request: LimitRequest): Promise<LimitData> {
  return post<LimitData>("/calculus/limit", request);
}

/**
 * Calcula una integral indefinida.
 * POST /api/v1/calculus/integrate
 */
export function integrateExpression(request: IntegrateRequest): Promise<IntegrateData> {
  return post<IntegrateData>("/calculus/integrate", request);
}

/**
 * Calcula una integral definida.
 * POST /api/v1/calculus/definite_integral
 */
export function definiteIntegralExpression(
  request: DefiniteIntegralRequest,
): Promise<DefiniteIntegralData> {
  return post<DefiniteIntegralData>("/calculus/definite_integral", request);
}

// ... (funciones anteriores)

export interface PlotRequest {
  expression: string;
  variable?: string;
  min_x?: number;
  max_x?: number;
}

export async function plotExpression(
  request: PlotRequest,
): Promise<PlotData> {
  return post<PlotData>("/calculus/plot", request);
}