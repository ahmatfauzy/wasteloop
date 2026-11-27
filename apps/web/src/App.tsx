import { useCallback, useEffect, useState } from "react";
import { Button } from "@wasteloop/ui/components/button";
import type { HealthResponse } from "@wasteloop/shared";

type HealthState =
  | { status: "loading" }
  | { status: "ready"; health: HealthResponse }
  | { status: "error"; message: string };

const apiBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export default function App() {
  const [state, setState] = useState<HealthState>({ status: "loading" });

  const refresh = useCallback(async () => {
    setState({ status: "loading" });
    try {
      const response = await fetch(`${apiBaseUrl}/api/health`);
      if (!response.ok) throw new Error(`Server merespons ${response.status}`);
      setState({ status: "ready", health: (await response.json()) as HealthResponse });
    } catch {
      setState({ status: "error", message: "API belum dapat dijangkau. Pastikan server berjalan." });
    }
  }, []);

  useEffect(() => {
    void refresh();
  }, [refresh]);

  return (
    <main className="workspace">
      <header className="topline">
        <span className="wordmark">Wasteloop</span>
        <span className="environment">DEVELOPMENT</span>
      </header>

      <section className="status-panel" aria-labelledby="page-title">
        <p className="eyebrow">Ruang kerja</p>
        <h1 id="page-title">Fondasi project siap.</h1>
        <p className="intro">Starter React, FastAPI, PostgreSQL, dan Cloudinary disusun dalam satu monorepo.</p>

        <div className="connection" aria-live="polite" aria-busy={state.status === "loading"}>
          <span className={`indicator indicator-${state.status}`} aria-hidden="true" />
          <div>
            <p className="connection-title">
              {state.status === "loading" && "Memeriksa koneksi API"}
              {state.status === "ready" && "API terhubung"}
              {state.status === "error" && "API belum terhubung"}
            </p>
            <p className="connection-detail">
              {state.status === "loading" && "Menghubungi server lokal…"}
              {state.status === "ready" && `Status: ${state.health.status}`}
              {state.status === "error" && state.message}
            </p>
          </div>
        </div>

        <Button className="refresh-button" type="button" variant="outline" onClick={() => void refresh()} disabled={state.status === "loading"}>
          {state.status === "loading" ? "Memeriksa…" : "Periksa lagi"}
        </Button>
      </section>

      <footer className="footer">Starter workspace · Apps / Web</footer>
    </main>
  );
}
