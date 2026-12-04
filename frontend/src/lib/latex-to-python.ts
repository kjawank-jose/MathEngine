// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

export interface ConversionResult {
  python: string;
  unsupported: string[];
  warning: string | null;
}

export function latexToPython(latex: string): ConversionResult {
  let result = latex;
  const unsupported: string[] = [];

  // 1. LIMPIEZA INICIAL DE UNICODE Y SIGNOS DE DÓLAR
  result = result.replace(/\$/g, ""); // Eliminar $$
  result = result.replace(/−/g, "-"); // Convertir menos Unicode a guion normal
  result = result.replace(/∗/g, "*"); // Convertir asterisco Unicode a * normal
  result = result.replace(/×/g, "*"); // Convertir signo de multiplicar
  result = result.replace(/÷/g, "/"); // Convertir signo de dividir

  // 2. ELIMINAR COMANDOS ESPECÍFICOS DE MATHLIVE
  result = result.replace(/_\{[^}]*\}\^\{[^}]*\}/g, "");
  result = result.replace(/\\i{1,3}int/g, "");
  result = result.replace(/\\mathrm\{d\}\s*[a-zA-Z\\]+/g, "");
  result = result.replace(/\bd\s*[a-zA-Z\\]+/g, "");
  result = result.replace(/\\lim_\{[^}]*\}/g, "");
  result = result.replace(/\\to/g, "");

  // 3. REEMPLAZOS BÁSICOS (Trigonometría, constantes, etc.)
  const LATEX_REPLACEMENTS: Array<[RegExp, string]> = [
    [/\\left/g, ""], [/\\right/g, ""], [/\\,/g, ""],
    [/\\;/g, ""], [/\\quad/g, ""], [/\\qquad/g, ""], [/\\ /g, ""],
    [/\\sin/g, "sin"], [/\\cos/g, "cos"], [/\\tan/g, "tan"],
    [/\\cot/g, "cot"], [/\\sec/g, "sec"], [/\\csc/g, "csc"],
    [/\\arcsin/g, "asin"], [/\\arccos/g, "acos"], [/\\arctan/g, "atan"],
    [/\\ln/g, "log"], [/\\log/g, "log"], [/\\exp/g, "exp"],
    [/\\sqrt/g, "sqrt"], [/\\cbrt/g, "cbrt"],
    [/\\pi/g, "pi"], [/\\infty/g, "oo"], [/\\theta/g, "theta"], [/\\phi/g, "phi"],
    [/\\times/g, "*"], [/\\div/g, "/"], [/\\cdot/g, "*"],
    [/\\text\{=\}/g, " = "],
    [/\\mathrm\{=\}/g, " = "],
    [/\\{/g, "("], [/\\}/g, ")"], [/\\\\/g, ""],
  ];

  for (const [pattern, replacement] of LATEX_REPLACEMENTS) {
    result = result.replace(pattern, replacement);
  }

  // 4. LIMPIEZA DE FRACCIONES Y EXPONENTES
  result = convertFractions(result);
  result = result.replace(/\^\{([^}]+)\}/g, "^($1)");
  result = result.replace(/\^{(\w)}/g, "^$1");
  result = result.replace(/sqrt\{([^}]+)\}/g, "sqrt($1)");
  result = result.replace(/sqrt\{(\w)\}/g, "sqrt($1)");
  result = result.replace(/\{([^}]+)\}/g, "($1)");

  // 5. LIMPIEZA FINAL ESTRICTA
  result = result.replace(/[^0-9a-zA-Z\s\+\-\*/\(\)\^\.\=]/g, "");
  result = result.replace(/\s+/g, " ").trim();

  let warning: string | null = null;
  if (unsupported.length > 0) {
    warning = `Símbolos no soportados: ${unsupported.join(", ")}`;
  }

  return { python: result, unsupported, warning };
}

function convertFractions(text: string): string {
  let result = text;
  let iterations = 0;
  while (result.includes("\\frac") && iterations < 10) {
    iterations++;
    const match = findFraction(result);
    if (!match) break;
    result = result.replace(match.full, `(${match.numerator})/(${match.denominator})`);
  }
  return result;
}

interface FractionMatch { full: string; numerator: string; denominator: string; }

function findFraction(text: string): FractionMatch | null {
  const start = text.indexOf("\\frac");
  if (start === -1) return null;
  let i = start + 5;
  if (i >= text.length || text[i] !== "{") return null;
  const numStart = i + 1;
  let depth = 1; i++;
  while (i < text.length && depth > 0) {
    if (text[i] === "{") depth++;
    else if (text[i] === "}") depth--;
    i++;
  }
  if (depth !== 0) return null;
  const numerator = text.slice(numStart, i - 1);
  if (i >= text.length || text[i] !== "{") return null;
  const denStart = i + 1; depth = 1; i++;
  while (i < text.length && depth > 0) {
    if (text[i] === "{") depth++;
    else if (text[i] === "}") depth--;
    i++;
  }
  if (depth !== 0) return null;
  const denominator = text.slice(denStart, i - 1);
  return { full: text.slice(start, i), numerator, denominator };
}