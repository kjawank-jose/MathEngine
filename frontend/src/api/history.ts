// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { post } from "../lib/http";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

export interface HistoryItem {
  id: number;
  trace_id: string;
  module: string;
  operation: string;
  input_str: string;
  result_str: string;
  steps_json: unknown[] | null;
  created_at: string;
}

export interface HistoryListData {
  items: HistoryItem[];
  total: number;
}

export interface SaveHistoryRequest {
  trace_id: string;
  module: string;
  operation: string;
  input_str: string;
  result_str: string;
  steps_json?: unknown[];
}

// ---------------------------------------------------------------------------
// Funciones de API
// ---------------------------------------------------------------------------

/**
 * Guarda una operación en el historial.
 * POST /api/v1/history
 */
export async function saveHistory(request: SaveHistoryRequest): Promise<HistoryItem> {
  return post<HistoryItem>("/history", request);
}

/**
 * Obtiene la lista del historial.
 * GET /api/v1/history
 */
export async function getHistory(skip: number = 0, limit: number = 50): Promise<HistoryListData> {
  // Nota: Como nuestro cliente `post` solo hace POST, usaremos fetch directamente para el GET.
  const response = await fetch(`/api/v1/history?skip=${skip}&limit=${limit}`);
  const json = await response.json();
  if (!json.ok || !json.data) {
    throw new Error(json.error?.message || "Error al obtener el historial");
  }
  return json.data as HistoryListData;
}

/**
 * Elimina un elemento específico del historial.
 * DELETE /api/v1/history/{id}
 */
export async function deleteHistoryItem(id: number): Promise<{ deleted: number }> {
  const response = await fetch(`/api/v1/history/${id}`, { method: "DELETE" });
  const json = await response.json();
  if (!json.ok) {
    throw new Error(json.error?.message || "Error al eliminar el registro");
  }
  return json.data;
}

/**
 * Borra todo el historial.
 * DELETE /api/v1/history
 */
export async function clearHistory(): Promise<{ message: string }> {
  const response = await fetch("/api/v1/history", { method: "DELETE" });
  const json = await response.json();
  if (!json.ok) {
    throw new Error(json.error?.message || "Error al borrar el historial");
  }
  return json.data;
}