<template>
  <div class="custom-layout">
    <header class="custom-header">
      <NuxtLink to="/">⬅ ត្រឡប់ទៅទំព័រដើម</NuxtLink>
    </header>

    <main class="custom-content">
      <slot />
    </main>
  </div>
</template>

<style scoped>
.custom-layout {
  background: linear-gradient(135deg, #00dc82 0%, #35495e 100%); /* ពណ៌ gradient ស្អាត */
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
.custom-header {
  padding: 20px;
}
.custom-header a {
  color: white;
  text-decoration: none;
  font-weight: bold;
}
.custom-content {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center; /* រុញខ្លឹមសារឱ្យនៅចំកណ្តាលអេក្រង់ធ្លុប */
}
</style>