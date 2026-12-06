// MathEngine — Developed by BoxStone
// Technical namespace: kjwank
// © 2026 BoxStone. Todos los derechos reservados.
// Este archivo forma parte de MathEngine y se distribuye bajo la licencia propietaria del proyecto.
// Consultar el archivo LICENSE en la raíz del repositorio.

import { useState } from "react";

import { AlgebraPage } from "./pages/AlgebraPage";
import { CalculusPage } from "./pages/CalculusPage";
import { LinearAlgebraPage } from "./pages/LinearAlgebraPage";
import { DifferentialEquationsPage } from "./pages/DifferentialEquationsPage";
import { HistoryPage } from "./pages/HistoryPage";
import { TransformsPage } from "./pages/TransformsPage";

type Tab = "algebra" | "calculus" | "linear-algebra" | "edo" | "transforms" | "history";

function App() {
  const [activeTab, setActiveTab] = useState<Tab>("algebra");

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b border-gray-200 shadow-sm">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">MathEngine</h1>
            <p className="text-sm text-gray-500">
              Plataforma de resolución matemática y científica
            </p>
          </div>
          <span className="text-xs text-gray-400">v1.0.0</span>
        </div>
      </header>

      <nav className="bg-white border-b border-gray-200">
        <div className="max-w-6xl mx-auto px-4 flex gap-1 overflow-x-auto">
          <TabButton
            active={activeTab === "algebra"}
            onClick={() => setActiveTab("algebra")}
            label="Álgebra"
          />
          <TabButton
            active={activeTab === "calculus"}
            onClick={() => setActiveTab("calculus")}
            label="Cálculo"
          />
          <TabButton
            active={activeTab === "linear-algebra"}
            onClick={() => setActiveTab("linear-algebra")}
            label="Álgebra Lineal"
          />
          <TabButton
            active={activeTab === "edo"}
            onClick={() => setActiveTab("edo")}
            label="Ecuaciones Diferenciales"
          />
          <TabButton
            active={activeTab === "history"}
            onClick={() => setActiveTab("history")}
            label="Historial"
          />
          <TabButton
            active={activeTab === "transforms"}
            onClick={() => setActiveTab("transforms")}
            label="Transformadas"
          />
        </div>
      </nav>

      <main className="max-w-6xl mx-auto px-4 py-8">
        {activeTab === "algebra" && <AlgebraPage />}
        {activeTab === "calculus" && <CalculusPage />}
        {activeTab === "linear-algebra" && <LinearAlgebraPage />}
        {activeTab === "edo" && <DifferentialEquationsPage />}
        {activeTab === "history" && <HistoryPage />}
        {activeTab === "transforms" && <TransformsPage />}
      </main>

      <footer className="max-w-6xl mx-auto px-4 py-6 text-center text-xs text-gray-400">
        © 2026 BoxStone. Todos los derechos reservados.
      </footer>
    </div>
  );
}

interface TabButtonProps {
  active: boolean;
  onClick: () => void;
  label: string;
}

function TabButton({ active, onClick, label }: TabButtonProps) {
  return (
    <button
      onClick={onClick}
      className={`px-4 py-3 text-sm font-medium border-b-2 transition-colors whitespace-nowrap ${
        active
          ? "border-blue-600 text-blue-600"
          : "border-transparent text-gray-600 hover:text-gray-900"
      }`}
    >
      {label}
    </button>
  );
}

export default App;
