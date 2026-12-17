import React from "react";
import { createRoot } from "react-dom/client";
import "./style.css";

function App() {
  return (
    <main>
      <p className="eyebrow">SMART CITY · BLOCKCHAIN</p>
      <h1>Urban Infrastructure Portal</h1>
      <p>Starter React portal. Connect this interface to the FastAPI backend.</p>
      <a href="http://127.0.0.1:8000/docs" target="_blank" rel="noreferrer">
        Open backend API
      </a>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
