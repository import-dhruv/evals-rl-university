/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: {
          950: "#0b0d10",
          900: "#101317",
          850: "#15191e",
          800: "#1b2026",
          700: "#252c34",
          600: "#35404b",
        },
        accent: {
          blue: "#7c9cf5",
          green: "#5cc8a6",
          amber: "#d6a15c",
          red: "#e07b84",
        },
      },
      fontFamily: {
        sans: ["Inter", "ui-sans-serif", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "ui-monospace", "SFMono-Regular", "monospace"],
      },
    },
  },
  plugins: [],
};
