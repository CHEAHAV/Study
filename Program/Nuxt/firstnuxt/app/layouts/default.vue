<template>
  <div class="site-layout">
    <header class="site-header">
      <div class="logo">My Website Logo</div>
      <nav class="nav-links">
        <NuxtLink to="/">ទំព័រដើម</NuxtLink>
        <NuxtLink to="/about">អំពីយើង</NuxtLink>
        <NuxtLink to="/contact">ទំនាក់ទំនង</NuxtLink>
        <NuxtLink to="/image">រូបភាព</NuxtLink>
        <NuxtLink to="/table">តារាង</NuxtLink>
      </nav>
    </header>

    <main class="site-content">
      <slot />
    </main>

    <footer class="site-footer">
      <p>&copy; 2026 រក្សាសិទ្ធិគ្រប់យ៉ាងដោយខ្ញុំបាទ</p>
    </footer>
  </div>
</template>