import path from "node:path";
import { fileURLToPath } from "node:url";
import tailwindcss from "@tailwindcss/vite";
import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

const rootDir = path.dirname(fileURLToPath(import.meta.url));

function readRequiredPort(value: string | undefined, name: string): number {
  const port = Number(value);
  if (!Number.isInteger(port) || port < 1 || port > 65535) {
    throw new Error(`${name} must be an integer between 1 and 65535`);
  }
  return port;
}

export default defineConfig(({ mode }) => {
  const envDir = path.resolve(rootDir, "../..");
  const env = loadEnv(mode, envDir, "");
  const apiBaseUrl = env.VITE_API_BASE_URL;
  if (!apiBaseUrl) {
    throw new Error("VITE_API_BASE_URL must be set in the root .env file");
  }
  if (!env.WEB_HOST) {
    throw new Error("WEB_HOST must be set in the root .env file");
  }

  return {
    envDir,
    plugins: [react(), tailwindcss()],
    resolve: {
      alias: { "@": path.resolve(rootDir, "src") },
    },
    server: {
      host: env.WEB_HOST,
      port: readRequiredPort(env.WEB_PORT, "WEB_PORT"),
      strictPort: true,
    },
  };
});
