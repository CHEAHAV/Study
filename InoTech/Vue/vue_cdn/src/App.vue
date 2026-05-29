<!-- Writable Computed -->
<script setup>
import { ref, computed } from 'vue'

const firstName = ref('John')
const lastName = ref('Doe')

const fullName = computed({
  // getter
  get() {
    return firstName.value + ' ' + lastName.value
  },
  // setter
  set(newValue) {
    // Note: we are using destructuring assignment syntax here.
    [firstName.value, lastName.value] = newValue.split(' ')
  }
})
</script>

<template>
  <h1>{{ firstName }}</h1>
  <h2>{{ lastName }}</h2>
  <h3>{{ fullName }}</h3>
</template>

<!-- Getting the Previous Value -->
<!-- <template>
  <h1>{{ alwaysSmall }}</h1>
</template>

<script setup>
import {ref, computed } from 'vue';

  const count = ref(2)
  const alwaysSmall = computed((previous)=>{
    if(count.value <= 3){
      return count.value
    }
    return previous
  })
</script> -->

<!-- <script setup>
import { ref, computed } from 'vue'

const count = ref(2)

const alwaysSmall = computed({
  get(previous) {
    if (count.value <= 3) {
      return count.value
    }

    return previous
  },
  set(newValue) {
    count.value = newValue * 2
  }
})
</script>

<template>
  <h1>{{ alwaysSmall }}</h1>
  <h1>{{ count }}</h1>
</template> -->

<!-- computed property -->
 <!-- <template>
  <h1>Has published books.</h1>
  <span>{{ publishedBookMessage }}</span>
 </template>

 <script setup>
import { reactive, computed } from 'vue';

  const author = reactive({
    name : "Snoopy pro",
    books:[
      'Vue2 -Advanced Guide',
      'Vue3 - Basic Guide',
      'Vue4 - The Mystery'
    ]
  })

  const publishedBookMessage = computed(()=>{
    return author.books.length> 0? 'Yes' : 'No'
  })
</script> -->