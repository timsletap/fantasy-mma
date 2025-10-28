/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        mma: {
          red: '#D71921',
          redDark: '#8B0A0F',
          redLight: '#FF2E37',
          black: '#0D0D0D',
          blackLight: '#1A1A1A',
          gray: '#2D2D2D',
          grayLight: '#404040',
          gold: '#FFD700',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      backgroundImage: {
        'gradient-radial': 'radial-gradient(var(--tw-gradient-stops))',
        'octagon': 'url("data:image/svg+xml,%3Csvg width=\'100\' height=\'100\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cpath d=\'M50,0 L66,12 L85,8 L95,24 L88,40 L95,55 L85,71 L66,75 L50,88 L34,75 L15,71 L5,55 L12,40 L5,24 L15,8 L34,12 Z\' fill=\'none\' stroke=\'%23D71921\' stroke-width=\'2\'/%3E%3C/svg%3E")',
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      }
    },
  },
  plugins: [],
}

