module.exports = {
  content: ['../src/index.src.html'],
  theme: {
    extend: {
      colors: {
        navy: { DEFAULT: '#4A161C', deep: '#2A0D11', light: '#62222A' },
        ivory: { DEFAULT: '#F5EFE4', soft: '#FAF8F2', dark: '#E7DFCB' },
        gold: { DEFAULT: '#C67B4E', light: '#E5B08C', dark: '#95532E' },
        ink: { DEFAULT: '#231C1A', muted: '#756862' },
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
