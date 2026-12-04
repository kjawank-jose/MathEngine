// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useEffect, useRef, useState, type FormEvent } from "react";
// IMPORTANTE: Importar el motor de MathLive (registra el custom element)
import "mathlive";
import type { MathfieldElement } from "mathlive";
import "mathlive/static.css";
import "mathlive/fonts.css";

import { latexToPython } from "../lib/latex-to-python";

interface MathEditorProps {
  label: string;
  placeholder?: string;
  onSubmit: (pythonExpression: string) => void;
  isLoading?: boolean;
  buttonText?: string;
}

export function MathEditor({
  label,
  placeholder = "Escribe una expresión matemática",
  onSubmit,
  isLoading = false,
  buttonText = "Resolver",
}: MathEditorProps) {
  const mfRef = useRef<MathfieldElement>(null);
  const [latex, setLatex] = useState("");
  const [warning, setWarning] = useState<string | null>(null);

  useEffect(() => {
    const mf = mfRef.current;
    if (!mf) return;

    // Política manual para controlar nosotros el teclado virtual
    mf.mathVirtualKeyboardPolicy = "manual";

    // Escuchar cuando el usuario escribe
    const handleInput = () => {
      setLatex(mf.getValue("latex"));
      setWarning(null);
    };

    mf.addEventListener("input", handleInput);

    return () => {
      mf.removeEventListener("input", handleInput);
    };
  }, []);

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const mf = mfRef.current;
    if (!mf) return;

    const latexValue = mf.getValue("latex");
    if (!latexValue || latexValue.trim().length === 0) return;

    const { python, warning: conversionWarning } = latexToPython(latexValue);

    if (conversionWarning) {
      setWarning(conversionWarning);
      return;
    }

    console.log("LaTeX original:", latexValue);
    console.log("Python convertido:", python);

    onSubmit(python);

    onSubmit(python);
  };

  const handleClear = () => {
    const mf = mfRef.current;
    if (mf) {
      mf.setValue("");
      setLatex("");
      setWarning(null);
    }
  };

  const toggleKeyboard = () => {
    const mf = mfRef.current;
    if (!mf) return;

    // Dar foco al editor
    mf.focus();

    // Controlar el teclado virtual global
    const keyboard = (window as any).mathVirtualKeyboard;
    if (keyboard) {
      if (keyboard.visible) {
        keyboard.hide();
      } else {
        keyboard.show();
      }
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">{label}</label>

        <div className="border border-gray-300 rounded-lg p-2 bg-white focus-within:ring-2 focus-within:ring-blue-500 focus-within:border-transparent">
          <math-field
            ref={mfRef}
            class="w-full min-h-[3rem] text-lg"
            placeholder={placeholder}
            smart-fence="true"
            smart-superscript="true"
            style={{ width: "100%", minHeight: "3rem", fontSize: "1.125rem" }}
          />
        </div>

        <button
          type="button"
          onClick={toggleKeyboard}
          className="mt-2 px-3 py-1.5 bg-gray-100 border border-gray-300 rounded text-sm text-gray-700 hover:bg-gray-200 transition-colors flex items-center gap-2"
        >
          ⌨️ Mostrar / Ocultar teclado
        </button>

        {warning && (
          <div className="mt-2 bg-yellow-50 border border-yellow-200 rounded p-2 text-sm text-yellow-800">
            ⚠️ {warning}
          </div>
        )}
      </div>

      <div className="flex gap-2 pt-2 border-t border-gray-100">
        <button
          type="submit"
          disabled={isLoading || latex.trim().length === 0}
          className="px-5 py-2.5 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-blue-300 disabled:cursor-not-allowed transition-colors"
        >
          {isLoading ? "Calculando..." : buttonText}
        </button>

        <button
          type="button"
          onClick={handleClear}
          className="px-5 py-2.5 bg-gray-200 text-gray-700 rounded-lg font-medium hover:bg-gray-300 transition-colors"
        >
          Limpiar
        </button>
      </div>
    </form>
  );
}
