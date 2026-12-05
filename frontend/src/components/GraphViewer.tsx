// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import Plot from "react-plotly.js";
import type { PlotData } from "../types/api";

interface GraphViewerProps {
  data: PlotData | null;
  title?: string;
}

export function GraphViewer({ data, title = "Gráfica de la función" }: GraphViewerProps) {
  if (!data || data.x.length === 0) {
    return null;
  }

  return (
    <div className="bg-white rounded-lg border border-gray-200 p-4 shadow-sm mt-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-2">{title}</h3>
      <Plot
        data={[
          {
            x: data.x,
            y: data.y,
            type: "scatter",
            mode: "lines",
            marker: { color: "#2563eb" }, // Azul de Tailwind
            name: "f(x)",
          },
        ]}
        layout={{
          width: 700, // Ancho adaptable
          height: 400,
          title: "",
          xaxis: { title: { text: "x" }, zeroline: true, zerolinecolor: "#9ca3af" },
          yaxis: { title: { text: "y" }, zeroline: true, zerolinecolor: "#9ca3af" },
          plot_bgcolor: "#f9fafb",
          paper_bgcolor: "#ffffff",
          margin: { l: 40, r: 20, t: 20, b: 40 },
        }}
        config={{ responsive: true, displayModeBar: false }} // Oculta la barra de herramientas para un look más limpio
        style={{ width: "100%", height: "400px" }}
      />
    </div>
  );
}