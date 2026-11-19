// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Componente para renderizar expresiones matemáticas con KaTeX.
 * Conforme a ME-009 sección 8 (campo result_latex).
 */

import { useMemo } from "react";
import katex from "katex";

// ---------------------------------------------------------------------------
// Tipos
// ---------------------------------------------------------------------------

interface MathRenderProps {
  /** Expresión en formato LaTeX. */
  latex: string;
  /** Si es true, se renderiza en modo bloque (centrado). */
  displayMode?: boolean;
  /** Clase CSS adicional. */
  className?: string;
}

// ---------------------------------------------------------------------------
// Componente
// ---------------------------------------------------------------------------

export function MathRender({
  latex,
  displayMode = false,
  className = "",
}: MathRenderProps) {
  const html = useMemo(() => {
    try {
      return katex.renderToString(latex, {
        displayMode,
        throwOnError: false,
        strict: false,
        trust: false,
      });
    } catch (error) {
      // Si hay un error en el LaTeX, mostramos un mensaje en lugar de romper.
      const message =
        error instanceof Error ? error.message : "Error al renderizar LaTeX";
      return `<span class="text-red-600 text-sm">${message}</span>`;
    }
  }, [latex, displayMode]);

  return (
    <span
      className={className}
      // KaTeX genera HTML seguro a partir del LaTeX, por eso usamos dangerouslySetInnerHTML.
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
}