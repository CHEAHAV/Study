<template>
  <div class="home-page">
    <h1>សូមស្វាគមន៍មកកាន់ Website ដំបូងរបស់ខ្ញុំ!</h1>
    <p>នេះគឺជាទំព័រដើម (Homepage) ដែលត្រូវបានបង្កើតឡើងដោយប្រើប្រាស់ Nuxt 3។</p>
    
    <nav class="navigation">
      <NuxtLink to="/about">ស្វែងយល់អំពីយើង (About)</NuxtLink> | 
      <NuxtLink to="/contact">ទាក់ទងមកយើង (Contact)</NuxtLink>
    </nav>
    <AppAlert />
  </div>
</template>

<script setup>
// មិនទាន់មាន Logic អ្វីឡើយសម្រាប់ពេលនេះ
</script>
<style scoped src="./home.css"></style>