// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Componente de entrada para expresiones matemáticas.
 * Reutilizable en todos los formularios de MathEngine.
 */

import { useState, type FormEvent } from "react";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

interface MathInputProps {
  /** Etiqueta del campo. */
  label: string;
  /** Texto de ayuda (placeholder). */
  placeholder?: string;
  /** Valor inicial. */
  defaultValue?: string;
  /** Callback al enviar el formulario. */
  onSubmit: (value: string) => void;
  /** Indica si el formulario está enviando datos. */
  isLoading?: boolean;
  /** Texto del botón. */
  buttonText?: string;
}

// ---------------------------------------------------------------------------
// Componente
// ---------------------------------------------------------------------------

export function MathInput({
  label,
  placeholder = "Ej. x^2 + 2*x",
  defaultValue = "",
  onSubmit,
  isLoading = false,
  buttonText = "Resolver",
}: MathInputProps) {
  const [value, setValue] = useState(defaultValue);

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = value.trim();
    if (trimmed.length > 0) {
      onSubmit(trimmed);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-3">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">
          {label}
        </label>
        <input
          type="text"
          value={value}
          onChange={(event) => setValue(event.target.value)}
          placeholder={placeholder}
          disabled={isLoading}
          className="w-full px-4 py-2.5 border border-gray-300 rounded-lg font-mono text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:bg-gray-100 disabled:cursor-not-allowed"
          autoComplete="off"
          spellCheck={false}
        />
      </div>
      <button
        type="submit"
        disabled={isLoading || value.trim().length === 0}
        className="px-5 py-2.5 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-blue-300 disabled:cursor-not-allowed transition-colors"
      >
        {isLoading ? "Calculando..." : buttonText}
      </button>
    </form>
  );
}