import type { Config } from "tailwindcss";

export default {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "var(--background)",
        foreground: "var(--foreground)",
        app: {
          bg: "#f8fafc",
          surface: "#ffffff",
          "surface-elevated": "#ffffff",
        },
        primary: {
          DEFAULT: "#0f766e",
          hover: "#0d9488",
          soft: "#ccfbf1",
          foreground: "#ffffff",
        },
        muted: {
          DEFAULT: "#64748b",
          soft: "#94a3b8",
        },
        border: {
          soft: "#f1f5f9",
        },
      },
      fontFamily: {
        sans: ["var(--font-dm-sans)", "DM Sans", "ui-sans-serif", "system-ui", "sans-serif"],
      },
      borderRadius: {
        card: "1rem",
        input: "0.75rem",
      },
      boxShadow: {
        card: "0 1px 3px 0 rgb(0 0 0 / 0.05), 0 1px 2px -1px rgb(0 0 0 / 0.05)",
        "card-hover": "0 4px 6px -1px rgb(0 0 0 / 0.07), 0 2px 4px -2px rgb(0 0 0 / 0.05)",
        glow: "0 0 40px -8px rgb(15 118 110 / 0.35)",
        "glow-lg": "0 0 60px -12px rgb(15 118 110 / 0.4)",
      },
      backgroundImage: {
        "gradient-hero": "linear-gradient(135deg, #0f766e 0%, #0d9488 40%, #06b6d4 70%, #6366f1 100%)",
        "gradient-cta": "linear-gradient(135deg, #0f766e 0%, #0d9488 50%, #14b8a6 100%)",
        "gradient-mesh": "radial-gradient(ellipse 80% 50% at 50% -20%, rgba(15, 118, 110, 0.25), transparent), radial-gradient(ellipse 60% 40% at 100% 50%, rgba(99, 102, 241, 0.12), transparent), radial-gradient(ellipse 50% 30% at 0% 80%, rgba(6, 182, 212, 0.15), transparent)",
        "gradient-card": "linear-gradient(135deg, rgba(255,255,255,0.95) 0%, rgba(255,255,255,0.85) 100%)",
      },
      animation: {
        "fade-in": "fadeIn 0.4s ease-out",
        "float": "float 6s ease-in-out infinite",
      },
      keyframes: {
        fadeIn: {
          "0%": { opacity: "0", transform: "translateY(8px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
        float: {
          "0%, 100%": { transform: "translateY(0)" },
          "50%": { transform: "translateY(-6px)" },
        },
      },
    },
  },
  plugins: [],
} satisfies Config;