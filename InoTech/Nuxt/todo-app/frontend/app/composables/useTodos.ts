export interface Todo {
  id: number
  title: string
  description?: string
  completed: boolean
  created_at: string
  updated_at?: string
}

export interface CreateTodoPayload {
  title: string
  description?: string
}

export interface UpdateTodoPayload {
  title?: string
  description?: string
  completed?: boolean
}

export const useTodos = () => {
  const config = useRuntimeConfig()
  const API = config.public.apiBase

  const todos = ref<Todo[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchTodos = async () => {
    loading.value = true
    error.value = null
    try {
      todos.value = await $fetch<Todo[]>(`${API}/todos`)
    } catch (e: any) {
      error.value = e?.message || 'Failed to load todos'
    } finally {
      loading.value = false
    }
  }

  const createTodo = async (payload: CreateTodoPayload) => {
    error.value = null
    try {
      const created = await $fetch<Todo>(`${API}/todos`, {
        method: 'POST',
        body: payload,
      })
      todos.value.unshift(created)
    } catch (e: any) {
      error.value = e?.message || 'Failed to create todo'
    }
  }

  const updateTodo = async (id: number, payload: UpdateTodoPayload) => {
    error.value = null
    try {
      const updated = await $fetch<Todo>(`${API}/todos/${id}`, {
        method: 'PATCH',
        body: payload,
      })
      const index = todos.value.findIndex(t => t.id === id)
      if (index !== -1) todos.value[index] = updated
    } catch (e: any) {
      error.value = e?.message || 'Failed to update todo'
    }
  }

  const deleteTodo = async (id: number) => {
    error.value = null
    try {
      await $fetch(`${API}/todos/${id}`, { method: 'DELETE' })
      todos.value = todos.value.filter(t => t.id !== id)
    } catch (e: any) {
      error.value = e?.message || 'Failed to delete todo'
    }
  }

  const clearCompleted = async () => {
    error.value = null
    try {
      await $fetch(`${API}/todos/completed/clear`, { method: 'DELETE' })
      todos.value = todos.value.filter(t => !t.completed)
    } catch (e: any) {
      error.value = e?.message || 'Failed to clear completed todos'
    }
  }

  const completedCount = computed(() => todos.value.filter(t => t.completed).length)
  const pendingCount = computed(() => todos.value.filter(t => !t.completed).length)

  return {
    todos,
    loading,
    error,
    fetchTodos,
    createTodo,
    updateTodo,
    deleteTodo,
    clearCompleted,
    completedCount,
    pendingCount,
  }
}