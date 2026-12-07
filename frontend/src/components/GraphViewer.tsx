// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import Plot from "react-plotly.js";
import type { PlotData } from "../types/api";

interface GraphViewerProps {
  data: PlotData | null;
  secondaryData?: PlotData | null;
  title?: string;
  primaryName?: string;
  secondaryName?: string;
}

export function GraphViewer({ 
  data, 
  secondaryData, 
  title = "Gráfica de la función",
  primaryName = "f(x)",
  secondaryName = "Aproximación"
}: GraphViewerProps) {
  if (!data || data.x.length === 0) {
    return null;
  }

  const traces: Plotly.Data[] = [
    {
      x: data.x,
      y: data.y,
      type: "scatter",
      mode: "lines",
      marker: { color: "#2563eb" }, // Azul
      name: primaryName,
      line: { width: 3 }
    },
  ];

  // Si hay datos secundarios, añadimos la curva roja punteada
  if (secondaryData && secondaryData.x.length > 0) {
    traces.push({
      x: secondaryData.x,
      y: secondaryData.y,
      type: "scatter",
      mode: "lines",
      marker: { color: "#dc2626" }, // Rojo
      name: secondaryName,
      line: { width: 2, dash: "dash" }
    });
  }

  return (
    <div className="bg-white rounded-lg border border-gray-200 p-4 shadow-sm mt-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-2">{title}</h3>
      <Plot
        data={traces}
        layout={{
          width: 700,
          height: 400,
          title: "",
          xaxis: { title: { text: "x" }, zeroline: true, zerolinecolor: "#9ca3af" },
          yaxis: { title: { text: "y" }, zeroline: true, zerolinecolor: "#9ca3af" },
          plot_bgcolor: "#f9fafb",
          paper_bgcolor: "#ffffff",
          margin: { l: 40, r: 20, t: 20, b: 40 },
          legend: { orientation: "h", y: -0.2 },
        }}
        config={{ responsive: true, displayModeBar: false }}
        style={{ width: "100%", height: "400px" }}
      />
    </div>
  );
}