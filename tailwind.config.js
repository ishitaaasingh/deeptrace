/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        cyber: {
          bg: "#030712",
          card: "rgba(17, 24, 39, 0.7)",
          border: "rgba(6, 182, 212, 0.2)",
          glow: "rgba(6, 182, 212, 0.4)",
          purpleGlow: "rgba(139, 92, 246, 0.4)",
        },
        neon: {
          cyan: "#06b6d4",
          violet: "#8b5cf6",
          pink: "#ec4899",
          yellow: "#eab308",
        }
      },
      boxShadow: {
        'neon-cyan': '0 0 15px rgba(6, 182, 212, 0.5)',
        'neon-purple': '0 0 15px rgba(139, 92, 246, 0.5)',
        'neon-pink': '0 0 15px rgba(236, 72, 153, 0.5)',
        'glass': '0 8px 32px 0 rgba(31, 38, 135, 0.37)',
      },
      animation: {
        'scan': 'scanLine 3s linear infinite',
        'grid-slide': 'gridSlide 20s linear infinite',
        'pulse-glow': 'pulseGlow 2s ease-in-out infinite',
      },
      keyframes: {
        scanLine: {
          '0%': { transform: 'translateY(-100%)' },
          '100%': { transform: 'translateY(100%)' },
        },
        gridSlide: {
          '0%': { backgroundPosition: '0 0' },
          '100%': { backgroundPosition: '0 40px' },
        },
        pulseGlow: {
          '0%, 100%': { opacity: '0.6', boxShadow: '0 0 10px rgba(6, 182, 212, 0.3)' },
          '50%': { opacity: '1.0', boxShadow: '0 0 25px rgba(6, 182, 212, 0.7)' },
        }
      }
    },
  },
  plugins: [],
}
