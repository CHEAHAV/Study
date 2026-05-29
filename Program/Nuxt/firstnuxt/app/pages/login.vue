<template>
  <div class="login-card">
    <h2>ចូលប្រើប្រាស់ប្រព័ន្ធ (Login)</h2>
    
    <form @submit.prevent="handleLogin">
      <div class="input-group">
        <label>អ៊ីមែល ឬ ឈ្មោះអ្នកប្រើប្រាស់</label>
        <input type="text" placeholder="បញ្ចូលឈ្មោះរបស់អ្នក..." />
      </div>

      <div class="input-group">
        <label>លេខសម្ងាត់</label>
        <input type="password" placeholder="បញ្ចូលលេខសម្ងាត់..." />
      </div>

      <button type="submit" class="btn-login">ចូលប្រើប្រាស់</button>
    </form>
  </div>
</template>

<script setup>
// 📢 នេះជាចំណុចសំខាន់បំផុត! ប្រាប់ Nuxt ឱ្យប្រើប្រាស់ custom.vue layout ជំនួស default.vue
definePageMeta({
  layout: 'custom'
})

const handleLogin = () => {
  alert('សាកល្បង Login បានជោគជ័យ!')
}
</script>

<style scoped>
.login-card {
  background: white;
  padding: 40px;
  border-radius: 12px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.2);
  width: 100%;
  max-width: 400px;
}
h2 {
  text-align: center;
  margin-bottom: 25px;
  color: #35495e;
}
.input-group {
  margin-bottom: 20px;
}
.input-group label {
  display: block;
  margin-bottom: 8px;
  color: #666;
  font-size: 0.9rem;
}
.input-group input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 6px;
  box-sizing: border-box;
}
.btn-login {
  width: 100%;
  padding: 12px;
  background-color: #00dc82;
  color: white;
  border: none;
  border-radius: 6px;
  font-weight: bold;
  cursor: pointer;
  font-size: 1rem;
}
.btn-login:hover {
  background-color: #00b369;
}
</style>