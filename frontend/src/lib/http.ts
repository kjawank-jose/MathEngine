// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Cliente HTTP base para comunicarse con el backend de MathEngine.
 * Conforme a ME-009 (Contrato de API).
 */

import type { ApiResponse, ApiError } from "../types/api";

// ---------------------------------------------------------------------------
// Configuración
// ---------------------------------------------------------------------------

// En desarrollo, el proxy de Vite (vite.config.ts) se encarga de redirigir
// /api al backend. En producción, esta variable se ajustaría si es necesario.
const API_BASE_URL = "/api/v1";

// ---------------------------------------------------------------------------
// Error personalizado
// ---------------------------------------------------------------------------

/**
 * Error que encapsula la respuesta de error del backend.
 */
export class ApiRequestError extends Error {
  public readonly code: string;
  public readonly details: string | null;
  public readonly module: string;
  public readonly operation: string;
  public readonly traceId: string;

  constructor(error: ApiError, traceId: string) {
    super(error.message);
    this.name = "ApiRequestError";
    this.code = error.code;
    this.details = error.details;
    this.module = error.module;
    this.operation = error.operation;
    this.traceId = traceId;
  }
}

// ---------------------------------------------------------------------------
// Función principal
// ---------------------------------------------------------------------------

/**
 * Realiza una llamada al backend y devuelve la data de la respuesta.
 *
 * @param endpoint Ruta relativa (ej. "/algebra/simplify").
 * @param body Cuerpo de la solicitud (se enviará como JSON).
 * @param method Método HTTP (por defecto POST).
 * @returns La data del resultado.
 * @throws ApiRequestError si el backend devuelve un error.
 * @throws Error si hay un problema de red.
 */
export async function post<T>(endpoint: string, body: unknown): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;

  let response: Response;
  try {
    response = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
    });
  } catch {
    // Error de red (backend caído, sin conexión, etc.)
    throw new Error(
      "No se pudo conectar con el servidor. Verifica que el backend esté funcionando.",
    );
  }

  let json: ApiResponse<T>;
  try {
    json = (await response.json()) as ApiResponse<T>;
  } catch {
    throw new Error(`Respuesta inválida del servidor (HTTP ${response.status}).`);
  }

  if (!json.ok || json.data === null) {
    // El backend devolvió un error estructurado (ME-009 sección 4).
    if (json.error) {
      throw new ApiRequestError(json.error, json.trace_id);
    }
    throw new Error("Error desconocido del servidor.");
  }

  return json.data;
}

// ---------------------------------------------------------------------------
// Utilidad para formatear errores
// ---------------------------------------------------------------------------

/**
 * Convierte cualquier error capturado en un mensaje legible.
 */
export function getErrorMessage(error: unknown): string {
  if (error instanceof ApiRequestError) {
    return error.details ? `${error.message} (${error.details})` : error.message;
  }
  if (error instanceof Error) {
    return error.message;
  }
  return "Ocurrió un error inesperado.";
}
