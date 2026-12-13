// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";

import { getHistory, deleteHistoryItem, clearHistory } from "../api/history";
import { MathRender } from "../components/MathRender";
import { ErrorAlert } from "../components/ErrorAlert";

export function HistoryPage() {
  const queryClient = useQueryClient();
  const [error, setError] = useState<Error | null>(null);

  const {
    data,
    isLoading,
    isError,
    error: queryError,
  } = useQuery({
    queryKey: ["history"],
    queryFn: () => getHistory(),
  });

  const deleteMutation = useMutation({
    mutationFn: (id: number) => deleteHistoryItem(id),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ["history"] }),
    onError: (err: Error) => setError(err),
  });

  const clearMutation = useMutation({
    mutationFn: () => clearHistory(),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ["history"] }),
    onError: (err: Error) => setError(err),
  });

  if (isLoading)
    return <div className="text-center py-10 text-gray-500">Cargando historial...</div>;
  if (isError) return <ErrorAlert error={queryError} />;

  const items = data?.items || [];

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center bg-white p-4 sm:p-6 rounded-lg border border-gray-200 shadow-sm gap-4">
        <div>
          <h2 className="text-lg sm:text-xl font-bold text-gray-800">Historial de Operaciones</h2>
          <p className="text-sm text-gray-500">Total de ejercicios guardados: {data?.total || 0}</p>
        </div>
        {items.length > 0 && (
          <button
            onClick={() => {
              if (confirm("¿Estás seguro de que quieres borrar todo el historial?")) {
                clearMutation.mutate();
              }
            }}
            disabled={clearMutation.isPending}
            className="w-full sm:w-auto px-5 py-3 min-h-[44px] bg-red-50 text-red-700 border border-red-200 rounded-lg hover:bg-red-100 transition-colors text-sm font-medium"
          >
            {clearMutation.isPending ? "Borrando..." : "Borrar todo"}
          </button>
        )}
      </div>

      {error && <ErrorAlert error={error} onClose={() => setError(null)} />}

      {items.length === 0 ? (
        <div className="text-center py-12 bg-white rounded-lg border border-gray-200">
          <p className="text-gray-500">No hay operaciones guardadas todavía.</p>
          <p className="text-sm text-gray-400 mt-2">
            Resuelve un ejercicio y haz clic en "Guardar" para verlo aquí.
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {items.map((item) => (
            <div
              key={item.id}
              className="bg-white p-4 sm:p-5 rounded-lg border border-gray-200 shadow-sm relative group"
            >
              <div className="flex justify-between items-start mb-3">
                <div className="flex flex-wrap gap-2 text-xs">
                  <span className="bg-blue-50 text-boxstone-blue px-2 py-1 rounded-full font-medium uppercase border border-blue-100">
                    {item.module}
                  </span>
                  <span className="bg-purple-50 text-purple-700 px-2 py-1 rounded-full font-medium uppercase border border-purple-100">
                    {item.operation}
                  </span>
                  <span className="text-gray-400 py-1">
                    {new Date(item.created_at + "Z").toLocaleString()}
                  </span>
                </div>
                <button
                  onClick={() => deleteMutation.mutate(item.id)}
                  disabled={deleteMutation.isPending}
                  className="text-gray-400 hover:text-red-600 transition-colors p-1"
                  title="Eliminar del historial"
                >
                  ✕
                </button>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
                <div className="bg-gray-50 p-3 rounded-lg overflow-x-auto">
                  <p className="text-xs text-gray-500 mb-1 font-medium">Entrada:</p>
                  <p className="font-mono text-sm text-gray-800 whitespace-pre-wrap">
                    {item.input_str}
                  </p>
                </div>
                <div className="bg-blue-50 p-3 rounded-lg overflow-x-auto">
                  <p className="text-xs text-gray-500 mb-1 font-medium">Resultado:</p>
                  <div className="text-blue-900">
                    <MathRender latex={item.result_str} />
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
