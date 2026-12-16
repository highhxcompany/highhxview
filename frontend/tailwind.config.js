/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  darkMode: "class",
  theme: {
    extend: {
      fontFamily: {
        sans: ["var(--font-geist-sans)", "system-ui", "sans-serif"],
        mono: ["var(--font-geist-mono)", "monospace"],
      },
      colors: {
        bg: {
          primary: "#080B14",
          secondary: "#0D1020",
          tertiary: "#111525",
          surface: "#1A2038",
          surface2: "#1F2640",
        },
        accent: {
          blue: "#6C8EFF",
          purple: "#A78BFA",
          green: "#34D399",
          pink: "#F472B6",
          amber: "#FBBF24",
        },
        border: {
          dim: "rgba(255,255,255,0.06)",
          mid: "rgba(255,255,255,0.10)",
          bright: "rgba(255,255,255,0.15)",
        },
      },
      animation: {
        "pulse-slow": "pulse 3s ease-in-out infinite",
        "float": "float 6s ease-in-out infinite",
        "glow": "glow 2s ease-in-out infinite alternate",
      },
      keyframes: {
        float: {
          "0%, 100%": { transform: "translateY(0px)" },
          "50%": { transform: "translateY(-10px)" },
        },
        glow: {
          from: { boxShadow: "0 0 20px rgba(108, 142, 255, 0.3)" },
          to: { boxShadow: "0 0 40px rgba(108, 142, 255, 0.6)" },
        },
      },
      backgroundImage: {
        "grad-blue-purple": "linear-gradient(135deg, #6C8EFF, #A78BFA)",
        "grad-green-blue": "linear-gradient(135deg, #34D399, #6C8EFF)",
        "grad-pink-purple": "linear-gradient(135deg, #F472B6, #A78BFA)",
      },
    },
  },
  plugins: [],
};
