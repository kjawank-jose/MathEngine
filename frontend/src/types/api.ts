// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Tipos TypeScript que reflejan el contrato de API de MathEngine.
 * Conforme a ME-009 (Contrato de API) secciones 4 y 8.
 */

// ---------------------------------------------------------------------------
// Estructura uniforme de respuesta (ME-009 sección 4)
// ---------------------------------------------------------------------------

export interface ApiError {
  code: string;
  message: string;
  details: string | null;
  module: string;
  operation: string;
}

export interface ApiWarning {
  code: string;
  message: string;
}

export interface ApiResponse<T> {
  ok: boolean;
  data: T | null;
  error: ApiError | null;
  warnings: ApiWarning[];
  trace_id: string;
}

export interface ApiSuccessResponse<T> extends ApiResponse<T> {
  ok: true;
  data: T;
  error: null;
}

export interface ApiErrorResponse extends ApiResponse<never> {
  ok: false;
  data: null;
  error: ApiError;
}

// ---------------------------------------------------------------------------
// Componentes comunes de los resultados (ME-009 sección 8)
// ---------------------------------------------------------------------------

export interface StepData {
  index: number;
  description: string;
  expression: string;
}

export interface VerificationData {
  method: string;
  passed: boolean;
  details: string | null;
}

// ---------------------------------------------------------------------------
// Álgebra (ME-009 sección 6.2)
// ---------------------------------------------------------------------------

export interface SimplifyData {
  input: string;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface FactorData {
  input: string;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface ExpandData {
  input: string;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface SolveData {
  input: string;
  variable: string;
  solutions: string[];
  solutions_latex: string[];
  solution_type: "unique" | "multiple" | "none";
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

// ---------------------------------------------------------------------------
// Cálculo (ME-009 sección 6.3)
// ---------------------------------------------------------------------------

export interface DifferentiateData {
  input: string;
  variable: string;
  order: number;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface LimitData {
  input: string;
  variable: string;
  point: string;
  direction: "+" | "-" | "+-";
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface IntegrateData {
  input: string;
  variable: string;
  type: "indefinite";
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface DefiniteIntegralData {
  input: string;
  variable: string;
  type: "definite";
  lower: string;
  upper: string;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

// ---------------------------------------------------------------------------
// Álgebra Lineal (ME-009 sección 6.4)
// ---------------------------------------------------------------------------

export interface DeterminantData {
  input: (string | number)[][];
  size: number;
  result: string;
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface InverseData {
  input: (string | number)[][];
  size: number;
  result: string[][];
  result_latex: string;
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;
}

export interface SolveSystemData {
  input: string[];
  variables: string[];
  size: number;
  solutions: Record<string, string>;
  solution_type: "unique" | "multiple" | "none";
  exact: boolean;
  steps: StepData[];
  verification: VerificationData;

}

// ... (tipos anteriores)

export interface PlotData {
  x: number[];
  y: number[];
}

export interface PlotResponse {
  ok: boolean;
  data: PlotData;
  error: null;
  warnings: [];
  trace_id: string;
}