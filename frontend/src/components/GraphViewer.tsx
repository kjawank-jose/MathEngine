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
  secondaryName = "Aproximación",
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
      line: { width: 2 },
    },
  ];

  if (secondaryData && secondaryData.x.length > 0) {
    traces.push({
      x: secondaryData.x,
      y: secondaryData.y,
      type: "scatter",
      mode: "lines",
      marker: { color: "#dc2626" }, // Rojo
      name: secondaryName,
      line: { width: 2, dash: "dash" },
    });
  }

  return (
    <div className="bg-white rounded-lg border border-gray-200 p-3 sm:p-4 shadow-sm mt-6 w-full">
      <h3 className="text-base sm:text-lg font-semibold text-gray-800 mb-2">{title}</h3>

      {/* Contenedor responsivo: altura 300px en móvil, 450px en pantallas grandes */}
      <div className="w-full h-[300px] sm:h-[450px]">
        <Plot
          data={traces}
          layout={{
            autosize: true, // Permite que se adapte al contenedor
            title: "",
            xaxis: {
              title: { text: "x" },
              zeroline: true,
              zerolinecolor: "#9ca3af",
              automargin: true, // Evita que se corten los números del eje
            },
            yaxis: {
              title: { text: "y" },
              zeroline: true,
              zerolinecolor: "#9ca3af",
              automargin: true,
            },
            plot_bgcolor: "#f9fafb",
            paper_bgcolor: "#ffffff",
            margin: { l: 40, r: 20, t: 20, b: 40 },
            legend: { orientation: "h", y: -0.2 },
          }}
          config={{ responsive: true, displayModeBar: false }}
          style={{ width: "100%", height: "100%" }}
          useResizeHandler={true} // Necesario para que Plotly recalcule si cambia el tamaño de la ventana
        />
      </div>
    </div>
  );
}
