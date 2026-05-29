// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  // ប្រាប់ Nuxt ថា រាល់កូដ Pages, Components, Layouts គឺស្ថិតនៅក្នុង Folder "app"
  srcDir: 'app/',
  css: [
    '~/assets/main.css'
  ],

  modules: [
    '@nuxtjs/tailwindcss'
  ],

  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },
})