/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx,ts,tsx}'],
  darkMode: 'class',
  theme: {
    extend: {
      boxShadow: {
        glow: '0 0 0 1px rgba(59,130,246,.15), 0 20px 60px rgba(15,23,42,.45)',
      },
      backgroundImage: {
        'hero-grid': 'radial-gradient(circle at top left, rgba(59,130,246,.15), transparent 24%), radial-gradient(circle at top right, rgba(168,85,247,.14), transparent 22%), linear-gradient(180deg, rgba(2,6,23,1), rgba(15,23,42,1))',
      },
    },
  },
  plugins: [],
}
