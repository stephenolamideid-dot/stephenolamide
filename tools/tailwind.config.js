module.exports = {
  content: ['../src/index.src.html'],
  theme: {
    extend: {
      colors: {
        navy: { DEFAULT: '#101D32', deep: '#0A1423', light: '#1B2D4A' },
        ivory: { DEFAULT: '#F3EEE3', soft: '#FAF8F2', dark: '#E7DFCB' },
        gold: { DEFAULT: '#B79A62', light: '#D2BE8E', dark: '#8E7440' },
        ink: { DEFAULT: '#1D2433', muted: '#6B7080' },
        line: '#E2DBC9',
        destructive: '#B3261E'
      },
      fontFamily: {
        heading: ['Caslon', 'Georgia', 'serif'],
        body: ['Figtree', 'system-ui', 'sans-serif'],
        mono: ['"IBM Plex Mono"', 'ui-monospace', 'monospace'],
        wordmark: ['Caslon', 'Georgia', 'serif']
      },
      maxWidth: { editorial: '1240px' }
    }
  }
};
