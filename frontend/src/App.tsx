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
import { TransformsPage } from "./pages/TransformsPage";
import { HistoryPage } from "./pages/HistoryPage";

type Tab = "algebra" | "calculus" | "linear-algebra" | "edo" | "transforms" | "history";

const TABS: { id: Tab; label: string; shortLabel: string }[] = [
  { id: "algebra", label: "Álgebra", shortLabel: "Álgebra" },
  { id: "calculus", label: "Cálculo", shortLabel: "Cálculo" },
  { id: "linear-algebra", label: "Álgebra Lineal", shortLabel: "Álg. Lineal" },
  { id: "edo", label: "Ecuaciones Diferenciales", shortLabel: "EDO" },
  { id: "transforms", label: "Transformadas", shortLabel: "Transform." },
  { id: "history", label: "Historial", shortLabel: "Historial" },
];

function App() {
  const [activeTab, setActiveTab] = useState<Tab>("algebra");

  return (
    <div className="min-h-dvh bg-gray-50 flex flex-col">
      <header className="bg-white border-b border-gray-200 shadow-sm">
        <div className="max-w-6xl mx-auto px-4 py-2 sm:py-3 flex items-center justify-between">
          <div className="flex items-center gap-3">
            {/* El logo de BoxStone */}
            <img
              src="/boxstone-logo.png"
              alt="BoxStone Logo"
              className="h-10 sm:h-12 w-auto object-contain"
            />
            <div>
              <h1 className="text-xl sm:text-2xl font-bold text-gray-900 leading-none">
                MathEngine
              </h1>
              <p className="hidden sm:block text-xs text-gray-500 mt-1">
                Plataforma de resolución matemática y científica
              </p>
            </div>
          </div>
          <span className="hidden sm:inline text-xs text-gray-400">v1.0.0</span>
        </div>
      </header>

      <nav className="bg-white border-b border-gray-200 sticky top-0 z-10 shadow-sm">
        <div className="max-w-6xl mx-auto px-2 sm:px-4 flex overflow-x-auto snap-x snap-mandatory scroll-smooth [&::-webkit-scrollbar]:hidden">
          {TABS.map((tab) => (
            <TabButton
              key={tab.id}
              active={activeTab === tab.id}
              onClick={() => setActiveTab(tab.id)}
              label={tab.label}
              shortLabel={tab.shortLabel}
            />
          ))}
        </div>
      </nav>

      <main className="max-w-6xl mx-auto px-4 py-6 w-full flex-1">
        {activeTab === "algebra" && <AlgebraPage />}
        {activeTab === "calculus" && <CalculusPage />}
        {activeTab === "linear-algebra" && <LinearAlgebraPage />}
        {activeTab === "edo" && <DifferentialEquationsPage />}
        {activeTab === "transforms" && <TransformsPage />}
        {activeTab === "history" && <HistoryPage />}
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
  shortLabel: string;
}

function TabButton({ active, onClick, label, shortLabel }: TabButtonProps) {
  return (
    <button
      onClick={onClick}
      className={`min-h-[44px] px-4 py-3 text-sm font-medium border-b-2 transition-colors flex items-center justify-center whitespace-nowrap snap-start ${
        active
          ? "border-boxstone-blue text-boxstone-blue" // <-- COLOR BOXSTONE
          : "border-transparent text-gray-600 hover:text-gray-900"
      }`}
    >
      <span className="hidden sm:inline">{label}</span>
      <span className="sm:hidden">{shortLabel}</span>
    </button>
  );
}

export default App;
