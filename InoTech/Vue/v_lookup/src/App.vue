<!-- v if, v else -->
<!-- <template>
  <h1 style="color: red" :style="'font-size: 1em'">hello</h1>
  <h1 style="color: red; font-size: 1em;">hello</h1>

<button @click="awesome = !awesome">Toggle</button>
<h1 v-if="awesome">Vue is awesome!</h1>
<h1 id="not" v-else>Oh no 😢</h1>

</template>

<script setup>
import { ref } from 'vue'

const awesome = ref(true)
</script> -->

<!-- v for -->
<!-- <template>
  <li v-for = "item in items">{{ item.message }}</li>
</template>

<script setup>
import {ref} from 'vue'
  const items = ref([{message : 'Food'},{message : 'Beer'}])
</script> -->

<!-- v for parent -->
<!-- <template>
  <li v-for = "(item, index) in items">{{ parentMessage }} - {{ index }} - {{ item.message }}</li>
</template>
<script setup>
import {ref} from 'vue'
  const parentMessage = ref('parent')
  const items = ref([{message : 'Food'}, {message : 'Beer'}])
</script> -->

<!-- v for  -->
<!-- <template>
  <li v-for="{ message } in items">
  {{ message }}
</li>

<li v-for="({ message }, index) in items">
  {{parentMessage}} {{ message }} {{ index }}
</li>
</template>

<script setup>
const parentMessage = 'Parent'
const items = [
  {message : 'Food'},
  {message : 'Beer'}
]

items.forEach((item, index) => {
  // has access to outer scope `parentMessage`
  // but `item` and `index` are only available in here
  console.log(parentMessage, item.message, index)
})
</script> -->

<!-- v-for with an Object -->
 <!-- <template>
  <ul>
    <li v-for="value in myObject">{{ value }}</li>
  </ul>
 </template>

 <script setup>
 import {reactive} from 'vue'
  const myObject = reactive({
    title : 'How to do list in vue',
    author : 'Monkey_D.Snoopy',
    published : '2026-03-03'
  })
</script> -->

<!-- v for with key, value and index-->
<template>
  <li v-for="(value, key, index) in myObject">
  {{index}}.{{ key }}: {{ value }}
</li>
</template>

<script setup>
 import {reactive} from 'vue'
  const myObject = reactive({
    title : 'How to do list in vue',
    author : 'Monkey_D.Snoopy',
    published : '2026-03-03'
  })
</script>

