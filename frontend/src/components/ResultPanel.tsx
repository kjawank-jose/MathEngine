// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useState } from "react";
import type { StepData, VerificationData } from "../types/api";
import { MathRender } from "./MathRender";
import { StepList } from "./StepList";
import { VerificationBadge } from "./VerificationBadge";

interface ResultPanelProps {
  title: string;
  input: string;
  result_latex: string;
  exact: boolean;
  steps?: StepData[];
  verification: VerificationData;
  onSave?: () => Promise<void>;
  isSaving?: boolean;
}

export function ResultPanel({
  title,
  input,
  result_latex,
  exact,
  steps = [],
  verification,
  onSave,
  isSaving = false,
}: ResultPanelProps) {
  const [saveStatus, setSaveStatus] = useState<"idle" | "success" | "error">("idle");

  const handleSave = async () => {
    if (!onSave) return;
    setSaveStatus("idle");
    try {
      await onSave();
      setSaveStatus("success");
      setTimeout(() => setSaveStatus("idle"), 3000); // Limpiar mensaje después de 3s
    } catch {
      setSaveStatus("error");
    }
  };

  return (
    <div className="space-y-4">
      <div className="bg-white rounded-lg border border-gray-200 p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-4 mb-4">
          <div className="flex items-center gap-4">
            <h2 className="text-xl font-semibold text-gray-800">{title}</h2>
            <span
              className={`text-xs px-2 py-1 rounded-full ${
                exact ? "bg-blue-100 text-blue-800" : "bg-orange-100 text-orange-800"
              }`}
            >
              {exact ? "Exacto" : "Aproximado"}
            </span>
          </div>
          
          {onSave && (
            <button
              onClick={handleSave}
              disabled={isSaving || saveStatus === "success"}
              className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2 ${
                saveStatus === "success"
                  ? "bg-green-100 text-green-800"
                  : "bg-gray-100 text-gray-700 hover:bg-gray-200"
              }`}
            >
              {saveStatus === "success" ? "✅ Guardado" : isSaving ? "Guardando..." : "💾 Guardar en historial"}
            </button>
          )}
        </div>

        <div className="mb-4">
          <p className="text-sm text-gray-500 mb-1">Expresión original</p>
          <div className="bg-gray-50 rounded p-3 text-gray-800">
            <MathRender latex={input} />
          </div>
        </div>

        <div>
          <p className="text-sm text-gray-500 mb-1">Resultado</p>
          <div className="bg-blue-50 rounded p-4 text-blue-900 text-lg">
            <MathRender latex={result_latex} displayMode />
          </div>
        </div>

        <div className="mt-4">
          <VerificationBadge verification={verification} />
        </div>
      </div>

      {steps.length > 0 && <StepList steps={steps} />}
    </div>
  );
}