// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useState } from "react";
import { useMutation } from "@tanstack/react-query";

import { MathEditor } from "../components/MathEditor";
import { ResultPanel } from "../components/ResultPanel";
import { ErrorAlert } from "../components/ErrorAlert";
import { solveOde } from "../api/differential_equations";
import { saveHistory } from "../api/history";
import type { OdeData } from "../api/differential_equations";

export function DifferentialEquationsPage() {
  const [functionName, setFunctionName] = useState("y");
  const [variableName, setVariableName] = useState("x");

  const mutation = useMutation<OdeData, Error, string>({
    mutationFn: (equation: string) => {
      if (!equation.trim()) throw new Error("La ecuación no puede estar vacía.");
      return solveOde({
        equation,
        function: functionName,
        variable: variableName,
      });
    },
  });

  const handleSave = async () => {
    if (!mutation.data) return;
    const data = mutation.data;
    
    const traceId = crypto.randomUUID();

    await saveHistory({
      trace_id: traceId,
      module: "differential_equations",
      operation: "solve_ode",
      input_str: data.input,
      result_str: data.result_latex,
      steps_json: data.steps,
    });
  };

  return (
    <div className="space-y-6">
      <div className="bg-white rounded-lg border border-gray-200 p-4 sm:p-6 space-y-4 shadow-sm">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Función incógnita
            </label>
            <input
              type="text"
              value={functionName}
              onChange={(e) => setFunctionName(e.target.value)}
              maxLength={1}
              className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Variable independiente
            </label>
            <input
              type="text"
              value={variableName}
              onChange={(e) => setVariableName(e.target.value)}
              maxLength={1}
              className="w-full px-4 py-3 min-h-[44px] border border-gray-300 rounded-lg font-mono text-base focus:outline-none focus:ring-2 focus:ring-boxstone-blue"
            />
          </div>
        </div>

        <MathEditor
          label="Ecuación diferencial"
          placeholder="Ej. y' + y = x"
          onSubmit={(val) => mutation.mutate(val)}
          isLoading={mutation.isPending}
          buttonText="Resolver EDO"
        />
      </div>

      {mutation.isError && <ErrorAlert error={mutation.error} onClose={() => mutation.reset()} />}

      {mutation.data && (
        <ResultPanel
          title="Solución de la Ecuación Diferencial"
          input={mutation.data.input}
          result_latex={mutation.data.result_latex}
          exact={mutation.data.exact}
          steps={mutation.data.steps}
          verification={mutation.data.verification}
          onSave={handleSave}
        />
      )}
    </div>
  );
}