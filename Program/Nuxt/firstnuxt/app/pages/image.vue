<template>
  <div class="about-page global-card">
    <h1>អំពីយើង (About Us)</h1>
    <p>ទំព័រនេះបង្ហាញពីរបៀបប្រើប្រាស់រូបភាពទាំងពីរប្រភេទនៅក្នុង Nuxt 3។</p>

    <div class="image-container">
      
      <div class="image-box">
        <h3>1. រូបភាពមកពី Network (URL)</h3>
        <img 
          src="https://i.pinimg.com/736x/01/00/9e/01009ee443b17fa65272f5aebbab175c.jpg" 
          alt="Network Image" 
          class="web-img"
        />
      </div>

      <div class="image-box">
        <h3>2. រូបភាពមកពីក្នុង Project (Local Assets)</h3>
        <img 
          src="@/assets/images/cat.png" 
          alt="Cat"  
          class="web-img local-placeholder"
        />
        <p class="note">សូមប្ដូរ src ទៅតាមផ្លូវរូបភាពពិតប្រាកដរបស់បងប្អូន (ដូចជា /image.png)។</p>
      </div>

    </div>
  </div>
</template>

<style scoped>
.about-page {
  text-align: center;
}
.image-container {
  display: flex;
  justify-content: center;
  gap: 30px;
  flex-wrap: wrap;
  margin-top: 30px;
}
.image-box {
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 15px;
  background: #fff;
  max-width: 350px;
  box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}
.image-box h3 {
  color: #35495e;
  margin-bottom: 15px;
  font-size: 1.1rem;
}
.web-img {
  width: 100%;
  height: 200px;
  object-fit: cover; /* ជួយឱ្យរូបភាពកាត់តម្រឹមសមាមាត្របានស្អាត មិនទាញសំប៉ែត */
  border-radius: 6px;
}
.local-placeholder {
  width: 100px;
  height: 100px;
  object-fit: contain;
  margin: 50px auto;
  display: block;
}
.note {
  font-size: 0.85rem;
  color: #888;
  margin-top: 10px;
}
</style>