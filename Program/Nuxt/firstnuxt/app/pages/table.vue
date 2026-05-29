<template>
  <div class="table-container global-card">
    <h2>📊 បញ្ជីទិន្នន័យគំរូ (Data Table)</h2>
    <p>ការប្រើប្រាស់ v-for ដើម្បីទាញទិន្នន័យមកដាក់ក្នុង HTML Table លើ Nuxt 3</p>

    <table class="custom-table">
      <thead>
        <tr>
          <th>ល.រ</th>
          <th>ចំណងជើង</th>
          <th>អ្នកនិពន្ធ</th>
          <th>ស្ថានភាព</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(item, index) in items" :key="index">
          <td>{{ index + 1 }}</td>
          <td class="text-bold">{{ item.title }}</td>
          <td>{{ item.author }}</td>
          <td>
            <span class="status-badge" :class="item.statusType">
              {{ item.status }}
            </span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
// 📢 ហៅមុខងារពី composables មកប្រើដោយផ្ទាល់ភ្លាមៗ (Auto-imported!)
const { items } = useBookData()
</script>

<style scoped>
.table-container {
  margin: 20px auto;
  max-width: 800px;
  padding: 20px;
}

h2 {
  color: #35495e;
  margin-bottom: 5px;
}

p {
  color: #666;
  font-size: 0.95rem;
  margin-bottom: 20px;
}

/* 🛠️ រចនាស្ទីលស្អាតៗសម្រាប់តារាង (Table Styling) */
.custom-table {
  width: 100%;
  border-collapse: collapse; /* ធ្វើឱ្យបន្ទាត់តារាងជាប់គ្នាឥតចន្លោះ */
  margin-top: 10px;
  font-size: 0.95rem;
  background-color: #fff;
}

.custom-table th, 
.custom-table td {
  padding: 12px 15px;
  text-align: left;
  border-bottom: 1px solid #ddd; /* បន្ទាត់ខណ្ឌជួរដេក */
}

/* រចនាផ្នែកក្បាលតារាង (Table Header) */
.custom-table th {
  background-color: #00dc82; /* ប្រើពណ៌បៃតង Nuxt */
  color: white;
  font-weight: bold;
}

/* ធ្វើឱ្យជួរដេកដូរពណ៌ឆ្លាស់គ្នា (Zebra Striping) មើលទៅស្រួលភ្នែក */
.custom-table tbody tr:nth-child(even) {
  background-color: #f8f9fa;
}

/* ពេលដាក់ Mouse ពីលើជួរដេក ឱ្យដូរពណ៌ហាយឡាយ */
.custom-table tbody tr:hover {
  background-color: #f1f3f5;
}

.text-bold {
  font-weight: bold;
  color: #2c3e50;
}

/* រចនាស្លាកសញ្ញាស្ថានភាព (Status Badges) */
.status-badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 0.85rem;
  font-weight: bold;
}
.status-badge.reading {
  background-color: #e3f2fd;
  color: #1e88e5;
}
.status-badge.completed {
  background-color: #e8f5e9;
  color: #43a047;
}
.status-badge.pending {
  background-color: #fff3e0;
  color: #fb8c00;
}
</style>