<!-- Displaying Filtered/Sorted Results -->
<!-- <template>
  <p>{{ numbers }}</p>
  <li v-for="n in evenNumbers">{{ n }}</li>
</template>

<script setup>
import {ref, computed} from 'vue'
const numbers = ref([1, 2, 3, 4, 5])
const evenNumbers = computed(() => {
  return numbers.value.filter((n) => n % 2 === 0)
})
</script> -->

<!-- nested v for loop -->
<!-- <template>
  <ul v-for="numbers in sets"><li v-for="n in even(numbers)">{{ n }}</li></ul>
</template>

<script setup>
import {ref} from 'vue'
  const sets = ref([[1, 2, 3, 4, 5],[6, 7, 8, 9, 10]])

  function even(numbers){
    return numbers.filter((number) => number % 2 == 0);
  }
</script> -->

<!-- Inline Handlers -->
 <!-- <template>
  <button @click="count--">revers1</button>
  <button @click="count++"> Add1</button>
  <p>Count is {{ count }}</p>
 </template>
 <script setup>
 import {ref} from 'vue'
 const count = ref(0)
</script> -->

<!-- Method Handlers -->
 <!-- <template>
  <button @click="greet">Greet</button>
 </template>

 <script setup>
  import {ref} from 'vue'
  const name = ref('Vue.js')

  function greet(event){
    alert(`Hello ${name.value}!`)
    
    if(event){
      alert(event.target.tagName)
    }
  }
</script> -->

<!-- Calling Methods in Inline Handlers -->
 <!-- <template>
  <button @click="say('Hello')"> Hello</button>
  <button @click="say('Bye')"> Bye</button>
 </template>
 <script setup>
  function say(message){
    alert(message)
  }
</script> -->

<!-- Accessing Event Argument in Inline Handlers -->
 <!-- <template>
  <button @click="warn(`Form cannot be submitted yet`, $event)">Submit1</button>
  <button @click="(event) => warn(`From cannot be submitted yet`, $event)">Submit2</button>
 </template>

 <script setup>
  function warn(message, event){
    if(event){
      event.preventDefault();
    }
    alert(message)
  }
</script> -->

<!-- input -->
<!-- <template>
 <input
  :value="text"
  @input="event => text = event.target.value">
<br><br>
<input v-model="text">
</template> -->

<!-- Text one line -->
<!-- <template>
  <p>Message is :  {{ message }}</p>
  <input v-model="message" placeholder="Edit me">
</template>

<script setup>
import {ref} from 'vue'
const message = ref('')
</script> -->

<!-- multiline -->
<!-- <template>
  <span> Multiline message is:</span>
  <p style="white-space: pre-line;">{{ message }}</p>
  <textarea v-model="message" placeholder="add multiline"></textarea>
</template>

<script setup>
  import {ref} from 'vue'
const message = ref('')
</script> -->

<!-- checkbox -->
<!-- <template>
<input type="checkbox" id="checkbox" v-model="checked">
<label for="checkbox">{{ checked }}</label>
</template>

<script setup>
import {ref} from 'vue'
const checked = ref(true)
</script> -->

<!-- multibox -->
<!-- <template>
  <div>Checked names: {{ checkedNames }}</div>

  <input type="checkbox" id="jack" value="Jack" v-model="checkedNames">
  <label for="jack">Jack</label>
 
  <input type="checkbox" id="john" value="John" v-model="checkedNames">
  <label for="john">John</label>
 
  <input type="checkbox" id="mike" value="Mike" v-model="checkedNames">
  <label for="mike">Mike</label>
</template>

<script setup>
import { ref } from 'vue'

const checkedNames = ref([])
</script> -->

<!-- Radio button -->
<!-- <template>
<div>Picked: {{ picked }}</div>

<input type="radio" id="one" value="One" v-model="picked" />
<label for="one">One</label>

<input type="radio" id="two" value="Two" v-model="picked" />
<label for="two">Two</label>
</template>

<script setup>
import { ref } from 'vue'
const picked = ref('One')
</script> -->

<!-- selected -->
<!-- <template>
  <span>Selected : {{selected}}</span>
  <br><br>

  <select v-model="selected">
    <option disabled value="">Please select one</option>
    <option>A</option>
    <option>B</option>
    <option>C</option>
    <option>D</option>
  </select>
</template>

<script setup>
import {ref} from 'vue'
const selected = ref('')
</script> -->

<!-- select with v for -->
<!-- <template>
  <div>Selected : {{ selected }}</div>

  <select v-model="selected">
    <option v-for="option in options" :value="option.value">{{ option.text }}</option>
  </select>
</template>

<script setup>
  import {ref} from 'vue'
  const selected = ref('A')
  const options = ref([
    {text : 'One', value : 'A'},
    {text : 'Two', value : 'B'},
    {text : 'Three', value : 'C'}
  ])
</script> -->

<!-- multiple select -->
<!-- <template>
  <span>Selected: {{ selected }}</span>

  <select v-model="selected" multiple>
    <option>A</option>
    <option>B</option>
    <option>C</option>
  </select>
</template>

<script setup>
import { ref } from 'vue'

const selected = ref([])
</script>

<style>
select[multiple] {
  width: 100px;
}
</style> -->

