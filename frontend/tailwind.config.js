/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        // Paleta "centro de operações espaciais"
        space: {
          900: "#070b16",
          800: "#0b1120",
          700: "#111a2e",
          600: "#1a2540",
          500: "#243352",
        },
        accent: {
          cyan: "#22d3ee",
          blue: "#3b82f6",
        },
        risk: {
          low: "#22c55e",
          medium: "#f59e0b",
          high: "#ef4444",
        },
      },
      fontFamily: {
        mono: ["'JetBrains Mono'", "ui-monospace", "monospace"],
      },
      boxShadow: {
        glow: "0 0 20px rgba(34, 211, 238, 0.25)",
      },
    },
  },
  plugins: [],
};
