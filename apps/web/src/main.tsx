import React from "react";
import ReactDOM from "react-dom/client";
import "@wasteloop/ui/globals.css";
import App from "./App";
import "./style.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
