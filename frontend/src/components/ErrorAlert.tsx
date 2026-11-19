// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Componente para mostrar errores de la API o de red.
 * Conforme a ME-009 sección 4.1 y ME-010 sección 9.
 */

import { ApiRequestError } from "../lib/http";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

interface ErrorAlertProps {
  error: unknown | null;
  onClose?: () => void;
}

// ---------------------------------------------------------------------------
// Utilidades
// ---------------------------------------------------------------------------

function getErrorInfo(error: unknown): {
  title: string;
  message: string;
  code: string | null;
  details: string | null;
} {
  if (error instanceof ApiRequestError) {
    // Error estructurado del backend (ME-009 sección 4.1)
    return {
      title: "Error del servidor",
      message: error.message,
      code: error.code,
      details: error.details,
    };
  }

  if (error instanceof Error) {
    // Error de red o de cliente
    return {
      title: "Error de conexión",
      message: error.message,
      code: null,
      details: null,
    };
  }

  return {
    title: "Error desconocido",
    message: "Ocurrió un error inesperado.",
    code: null,
    details: null,
  };
}

// ---------------------------------------------------------------------------
// Componente
// ---------------------------------------------------------------------------

export function ErrorAlert({ error, onClose }: ErrorAlertProps) {
  if (!error) {
    return null;
  }

  const { title, message, code, details } = getErrorInfo(error);

  return (
    <div className="bg-red-50 border border-red-200 rounded-lg p-4 flex gap-3">
      <div className="flex-shrink-0 text-red-600 text-xl">⚠</div>
      <div className="flex-1">
        <div className="flex items-center justify-between">
          <h4 className="font-semibold text-red-800">{title}</h4>
          {onClose && (
            <button
              onClick={onClose}
              className="text-red-600 hover:text-red-800 text-sm"
              aria-label="Cerrar error"
            >
              ✕
            </button>
          )}
        </div>
        <p className="text-red-700 text-sm mt-1">{message}</p>
        {code && (
          <p className="text-red-600 text-xs mt-1 font-mono">
            Código: {code}
          </p>
        )}
        {details && (
          <p className="text-red-600 text-xs mt-1 italic">{details}</p>
        )}
      </div>
    </div>
  );
}