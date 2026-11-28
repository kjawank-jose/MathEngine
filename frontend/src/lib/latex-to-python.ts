// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

/**
 * Conversión de LaTeX (de MathLive) a sintaxis compatible con safe_parser.
 */

const LATEX_REPLACEMENTS: Array<[RegExp, string]> = [
  [/\\left/g, ""],
  [/\\right/g, ""],
  [/\\,/g, ""],
  [/\\;/g, ""],
  [/\\quad/g, ""],
  [/\\qquad/g, ""],
  [/\\ /g, ""],
  [/\\sin/g, "sin"],
  [/\\cos/g, "cos"],
  [/\\tan/g, "tan"],
  [/\\cot/g, "cot"],
  [/\\sec/g, "sec"],
  [/\\csc/g, "csc"],
  [/\\arcsin/g, "asin"],
  [/\\arccos/g, "acos"],
  [/\\arctan/g, "atan"],
  [/\\ln/g, "log"],
  [/\\log/g, "log"],
  [/\\exp/g, "exp"],
  [/\\sqrt/g, "sqrt"],
  [/\\cbrt/g, "cbrt"],
  [/\\pi/g, "pi"],
  [/\\infty/g, "oo"],
  [/\\theta/g, "theta"],
  [/\\phi/g, "phi"],
  [/\\times/g, "*"],
  [/\\div/g, "/"],
  [/\\cdot/g, "*"],
  [/\\{/g, "("],
  [/\\}/g, ")"],
  [/\\\\/g, ""],
];

const UNSUPPORTED_SYMBOLS = [
  "\\int",
  "\\iint",
  "\\iiint",
  "\\partial",
  "\\nabla",
  "\\sum",
  "\\prod",
  "\\lim",
  "\\frac",
];

export interface ConversionResult {
  python: string;
  unsupported: string[];
  warning: string | null;
}

export function latexToPython(latex: string): ConversionResult {
  let result = latex;
  const unsupported: string[] = [];

  for (const symbol of UNSUPPORTED_SYMBOLS) {
    if (result.includes(symbol)) {
      unsupported.push(symbol);
    }
  }

  for (const [pattern, replacement] of LATEX_REPLACEMENTS) {
    result = result.replace(pattern, replacement);
  }

  result = convertFractions(result);

  // Manejo de exponentes y raíces
  result = result.replace(/\^\{([^}]+)\}/g, "^($1)");
  result = result.replace(/\^{(\w)}/g, "^$1");
  result = result.replace(/sqrt\{([^}]+)\}/g, "sqrt($1)");
  result = result.replace(/sqrt\{(\w)\}/g, "sqrt($1)");

  // Eliminar llaves residuales
  result = result.replace(/\{([^}]+)\}/g, "($1)");
  result = result.replace(/[\{\}]/g, "");

  // LIMPIEZA FINAL: Eliminar cualquier carácter que no esté permitido por safe_parser
  // safe_parser solo permite: letras, números, espacios, + - * / ( ) ^ .
  result = result.replace(/[^0-9a-zA-Z\s\+\-\*/\(\)\^\.]/g, "");

  result = result.replace(/\s+/g, " ").trim();

  let warning: string | null = null;
  if (unsupported.length > 0) {
    warning = `Los siguientes símbolos requieren un módulo específico y no se procesarán: ${unsupported.join(", ")}`;
  }

  return { python: result, unsupported, warning };
}

function convertFractions(text: string): string {
  let result = text;
  let iterations = 0;
  const maxIterations = 10;

  while (result.includes("\\frac") && iterations < maxIterations) {
    iterations++;
    const match = findFraction(result);
    if (!match) break;
    const { full, numerator, denominator } = match;
    result = result.replace(full, `(${numerator})/(${denominator})`);
  }

  return result;
}

interface FractionMatch {
  full: string;
  numerator: string;
  denominator: string;
}

function findFraction(text: string): FractionMatch | null {
  const start = text.indexOf("\\frac");
  if (start === -1) return null;

  let i = start + 5;
  if (i >= text.length || text[i] !== "{") return null;

  const numStart = i + 1;
  let depth = 1;
  i++;
  while (i < text.length && depth > 0) {
    if (text[i] === "{") depth++;
    else if (text[i] === "}") depth--;
    i++;
  }
  if (depth !== 0) return null;
  const numerator = text.slice(numStart, i - 1);

  if (i >= text.length || text[i] !== "{") return null;

  const denStart = i + 1;
  depth = 1;
  i++;
  while (i < text.length && depth > 0) {
    if (text[i] === "{") depth++;
    else if (text[i] === "}") depth--;
    i++;
  }
  if (depth !== 0) return null;
  const denominator = text.slice(denStart, i - 1);

  return { full: text.slice(start, i), numerator, denominator };
}