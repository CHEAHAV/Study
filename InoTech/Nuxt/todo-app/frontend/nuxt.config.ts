export default defineNuxtConfig({
  devtools: { enabled: true },

  runtimeConfig: {
    public: {
      apiBase: 'http://localhost:8000',
    },
  },

  app: {
    head: {
      title: 'Todos',
      link: [
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500&display=swap' },
      ],
    },
  },

  css: ['./app/assets/css/main.css'],

  future: { compatibilityVersion: 4 },   // ← add this for Nuxt 4

  compatibilityDate: '2024-04-03',
})