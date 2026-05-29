<!-- 1 -->
<!-- <template>
  <button @click="count++">
    count is : {{ count }}
  </button>
</template>

<style scoped>
  button{
    font-weight: bold;
  }
</style>

<script setup>
import{ref} from 'vue'
const count = ref(0)
</script> -->

<!-- 2 -->
<!-- <script>
export default {
  // Properties returned from data() become reactive state
  // and will be exposed on `this`.
  data() {
    return {
      count: 0
    }
  },

  // Methods are functions that mutate state and trigger updates.
  // They can be bound as event handlers in templates.
  methods: {
    increment() {
      this.count++
    }
  },

  // Lifecycle hooks are called at different stages
  // of a component's lifecycle.
  // This function will be called when the component is mounted.
  mounted() {
    console.log(`The initial count is ${this.count}.`)
  }
}
</script>

<template>
  <button @click="increment">Count is: {{ count }}</button>
</template> -->

<!-- 3 -->
 <script setup>
import { ref, onMounted } from 'vue';

 const count = ref(0)

 function increment(){
  count.value++
 }

 onMounted(()=>{
  console.log('The initial count is ${count.value}.')
 })

</script>

<template>
  <button @click="increment"> Count is : {{ count }}</button>
</template>