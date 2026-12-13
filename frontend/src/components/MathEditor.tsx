// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useEffect, useRef, useState, type FormEvent } from "react";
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
  const submitBtnRef = useRef<HTMLButtonElement>(null); // Referencia al botón
  const [latex, setLatex] = useState("");
  const [warning, setWarning] = useState<string | null>(null);

  useEffect(() => {
    const mf = mfRef.current;
    if (!mf) return;

    mf.mathVirtualKeyboardPolicy = "manual";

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

    mf.focus();

    const keyboard = (window as any).mathVirtualKeyboard;
    if (keyboard) {
      if (keyboard.visible) {
        keyboard.hide();
      } else {
        keyboard.show();
        // Desplazar la pantalla un poco hacia abajo para asegurar que el botón sea visible
        setTimeout(() => {
          submitBtnRef.current?.scrollIntoView({ behavior: "smooth", block: "center" });
        }, 100);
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

        {/* Botón de teclado ahora es full-width en móvil y más alto */}
        <button
          type="button"
          onClick={toggleKeyboard}
          className="mt-3 w-full sm:w-auto px-4 py-3 min-h-[44px] bg-gray-100 border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-200 active:bg-gray-300 transition-colors flex items-center justify-center gap-2"
        >
          ⌨️ Mostrar / Ocultar teclado
        </button>

        {warning && (
          <div className="mt-2 bg-yellow-50 border border-yellow-200 rounded p-3 text-sm text-yellow-800">
            ⚠️ {warning}
          </div>
        )}
      </div>

      <div className="flex flex-col sm:flex-row gap-3 pt-4 border-t border-gray-100">
        <button
          ref={submitBtnRef}
          type="submit"
          disabled={isLoading || latex.trim().length === 0}
          className="w-full sm:w-auto px-6 py-3.5 min-h-[44px] bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-blue-300 disabled:cursor-not-allowed transition-colors"
        >
          {isLoading ? "Calculando..." : buttonText}
        </button>

        <button
          type="button"
          onClick={handleClear}
          className="w-full sm:w-auto px-6 py-3.5 min-h-[44px] bg-gray-200 text-gray-700 rounded-lg font-medium hover:bg-gray-300 transition-colors"
        >
          Limpiar
        </button>
      </div>
    </form>
  );
}
