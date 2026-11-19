// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";

import App from "./App";
import "./index.css";

// ---------------------------------------------------------------------------
// Cliente de TanStack Query
// ---------------------------------------------------------------------------

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      // Reintentos: 1 para no esperar demasiado en desarrollo.
      retry: 1,
      // Tiempo de "frescura" de los datos: 5 minutos.
      staleTime: 5 * 60 * 1000,
      // No reconsultar al enfocar la ventana por defecto.
      refetchOnWindowFocus: false,
    },
  },
});

// ---------------------------------------------------------------------------
// Punto de entrada
// ---------------------------------------------------------------------------

const rootElement = document.getElementById("root");

if (!rootElement) {
  throw new Error("No se encontró el elemento #root en index.html");
}

createRoot(rootElement).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <App />
    </QueryClientProvider>
  </StrictMode>,
);