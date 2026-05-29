<script setup lang="ts">
import type { Todo } from '~/composables/useTodos'

const {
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
} = useTodos()

// ── State ──────────────────────────────────────────────────────
const newTitle = ref('')
const newDescription = ref('')
const showDescription = ref(false)
const filter = ref<'all' | 'active' | 'completed'>('all')
const editingId = ref<number | null>(null)
const editTitle = ref('')
const editDescription = ref('')
const deletingId = ref<number | null>(null)

// ── Lifecycle ──────────────────────────────────────────────────
onMounted(fetchTodos)

// ── Computed ───────────────────────────────────────────────────
const filteredTodos = computed(() => {
  if (filter.value === 'active') return todos.value.filter(t => !t.completed)
  if (filter.value === 'completed') return todos.value.filter(t => t.completed)
  return todos.value
})

// ── Actions ────────────────────────────────────────────────────
const handleAdd = async () => {
  const title = newTitle.value.trim()
  if (!title) return
  await createTodo({
    title,
    description: newDescription.value.trim() || undefined,
  })
  newTitle.value = ''
  newDescription.value = ''
  showDescription.value = false
}

const startEdit = (todo: Todo) => {
  editingId.value = todo.id
  editTitle.value = todo.title
  editDescription.value = todo.description || ''
}

const saveEdit = async () => {
  if (!editingId.value || !editTitle.value.trim()) return
  await updateTodo(editingId.value, {
    title: editTitle.value.trim(),
    description: editDescription.value.trim() || undefined,
  })
  editingId.value = null
}

const cancelEdit = () => {
  editingId.value = null
}

const toggleComplete = (todo: Todo) => {
  updateTodo(todo.id, { completed: !todo.completed })
}

const confirmDelete = async (id: number) => {
  deletingId.value = id
  setTimeout(async () => {
    await deleteTodo(id)
    deletingId.value = null
  }, 300)
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
  })
}
</script>

<template>
  <div class="page">
    <!-- Background decoration -->
    <div class="bg-blob" />

    <main class="container">
      <!-- ── Header ── -->
      <header class="header">
        <div class="header-top">
          <h1 class="logo">TASKS</h1>
          <div class="stats">
            <span class="stat">
              <span class="stat-num">{{ pendingCount }}</span>
              <span class="stat-label">pending</span>
            </span>
            <span class="stat-divider" />
            <span class="stat">
              <span class="stat-num">{{ completedCount }}</span>
              <span class="stat-label">done</span>
            </span>
          </div>
        </div>

        <p class="header-sub">
          {{ new Date().toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' }) }}
        </p>
      </header>

      <!-- ── Add Todo Form ── -->
      <div class="add-card">
        <div class="add-row">
          <input
            v-model="newTitle"
            class="add-input"
            placeholder="What needs to be done?"
            @keyup.enter="handleAdd"
          />
          <button class="btn-toggle-desc" :class="{ active: showDescription }" @click="showDescription = !showDescription" title="Add description">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
              <polyline points="14,2 14,8 20,8"/>
              <line x1="16" y1="13" x2="8" y2="13"/>
              <line x1="16" y1="17" x2="8" y2="17"/>
            </svg>
          </button>
          <button class="btn-add" @click="handleAdd" :disabled="!newTitle.trim()">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
              <line x1="12" y1="5" x2="12" y2="19"/>
              <line x1="5" y1="12" x2="19" y2="12"/>
            </svg>
            Add
          </button>
        </div>

        <Transition name="slide-down">
          <textarea
            v-if="showDescription"
            v-model="newDescription"
            class="add-desc"
            placeholder="Add a description (optional)..."
            rows="2"
          />
        </Transition>
      </div>

      <!-- ── Error ── -->
      <Transition name="fade">
        <div v-if="error" class="error-banner">
          ⚠ {{ error }}
        </div>
      </Transition>

      <!-- ── Filter tabs ── -->
      <div class="filters">
        <button
          v-for="f in ['all', 'active', 'completed']"
          :key="f"
          class="filter-btn"
          :class="{ active: filter === f }"
          @click="filter = f as any"
        >
          {{ f }}
        </button>

        <button
          v-if="completedCount > 0"
          class="filter-btn clear-btn"
          @click="clearCompleted"
        >
          Clear done ({{ completedCount }})
        </button>
      </div>

      <!-- ── Loading ── -->
      <div v-if="loading" class="loading">
        <div class="spinner" />
        <span>Loading tasks...</span>
      </div>

      <!-- ── Empty state ── -->
      <div v-else-if="filteredTodos.length === 0" class="empty">
        <div class="empty-icon">
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M9 11l3 3L22 4"/>
            <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>
          </svg>
        </div>
        <p v-if="filter === 'all'">No tasks yet — add one above!</p>
        <p v-else-if="filter === 'active'">No active tasks. Great work!</p>
        <p v-else>No completed tasks yet.</p>
      </div>

      <!-- ── Todo List ── -->
      <TransitionGroup v-else name="list" tag="ul" class="todo-list">
        <li
          v-for="todo in filteredTodos"
          :key="todo.id"
          class="todo-item"
          :class="{ completed: todo.completed, deleting: deletingId === todo.id }"
        >
          <!-- Editing Mode -->
          <div v-if="editingId === todo.id" class="edit-mode">
            <input
              v-model="editTitle"
              class="edit-input"
              @keyup.enter="saveEdit"
              @keyup.escape="cancelEdit"
              autofocus
            />
            <textarea
              v-model="editDescription"
              class="edit-desc"
              placeholder="Description (optional)..."
              rows="2"
            />
            <div class="edit-actions">
              <button class="btn-save" @click="saveEdit">Save</button>
              <button class="btn-cancel" @click="cancelEdit">Cancel</button>
            </div>
          </div>

          <!-- View Mode -->
          <template v-else>
            <button class="check-btn" :class="{ checked: todo.completed }" @click="toggleComplete(todo)">
              <svg v-if="todo.completed" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3">
                <polyline points="20 6 9 17 4 12"/>
              </svg>
            </button>

            <div class="todo-content" @dblclick="startEdit(todo)">
              <span class="todo-title">{{ todo.title }}</span>
              <span v-if="todo.description" class="todo-desc">{{ todo.description }}</span>
              <span class="todo-date">{{ formatDate(todo.created_at) }}</span>
            </div>

            <div class="todo-actions">
              <button class="action-btn edit" @click="startEdit(todo)" title="Edit">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/>
                  <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>
                </svg>
              </button>
              <button class="action-btn delete" @click="confirmDelete(todo.id)" title="Delete">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="3 6 5 6 21 6"/>
                  <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/>
                  <path d="M10 11v6M14 11v6"/>
                  <path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
                </svg>
              </button>
            </div>
          </template>
        </li>
      </TransitionGroup>

      <!-- ── Footer ── -->
      <footer class="footer">
        Built with Nuxt · FastAPI · PostgreSQL
      </footer>
    </main>
  </div>
</template>

<style scoped>
.page {
  min-height: 100vh;
  padding: 48px 16px 80px;
  position: relative;
  overflow: hidden;
}

.bg-blob {
  position: fixed;
  top: -200px;
  right: -200px;
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, rgba(200, 241, 53, 0.06) 0%, transparent 70%);
  pointer-events: none;
  z-index: 0;
}

.container {
  max-width: 640px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}

/* ── Header ── */
.header {
  margin-bottom: 36px;
}

.header-top {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  margin-bottom: 4px;
}

.logo {
  font-family: var(--font-display);
  font-size: 3rem;
  font-weight: 800;
  letter-spacing: -0.03em;
  color: var(--text);
  line-height: 1;
}

.stats {
  display: flex;
  align-items: center;
  gap: 12px;
  padding-bottom: 6px;
}

.stat {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-num {
  font-family: var(--font-display);
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--accent);
  line-height: 1;
}

.stat-label {
  font-size: 0.7rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.stat-divider {
  width: 1px;
  height: 28px;
  background: var(--border);
}

.header-sub {
  font-size: 0.875rem;
  color: var(--text-muted);
  font-style: italic;
}

/* ── Add Card ── */
.add-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 16px;
  margin-bottom: 16px;
  transition: border-color 0.2s;
}

.add-card:focus-within {
  border-color: var(--accent);
}

.add-row {
  display: flex;
  gap: 8px;
  align-items: center;
}

.add-input {
  flex: 1;
  background: transparent;
  border: none;
  color: var(--text);
  font-size: 1rem;
  padding: 4px 0;
}

.add-input::placeholder {
  color: var(--text-faint);
}

.btn-toggle-desc {
  padding: 8px;
  border-radius: 8px;
  color: var(--text-muted);
  transition: all 0.15s;
  flex-shrink: 0;
}

.btn-toggle-desc:hover,
.btn-toggle-desc.active {
  background: var(--accent-dim);
  color: var(--accent);
}

.btn-add {
  display: flex;
  align-items: center;
  gap: 6px;
  background: var(--accent);
  color: #000;
  font-weight: 600;
  font-size: 0.875rem;
  padding: 8px 16px;
  border-radius: 8px;
  transition: all 0.15s;
  flex-shrink: 0;
}

.btn-add:hover:not(:disabled) {
  background: #d9ff3f;
  transform: translateY(-1px);
}

.btn-add:disabled {
  opacity: 0.35;
  cursor: not-allowed;
}

.add-desc {
  width: 100%;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 8px;
  color: var(--text-muted);
  font-size: 0.875rem;
  padding: 10px 12px;
  resize: none;
  margin-top: 12px;
  transition: border-color 0.2s;
}

.add-desc::placeholder { color: var(--text-faint); }
.add-desc:focus { border-color: var(--accent); color: var(--text); }

/* ── Error ── */
.error-banner {
  background: rgba(255, 92, 92, 0.1);
  border: 1px solid rgba(255, 92, 92, 0.3);
  border-radius: 8px;
  padding: 10px 14px;
  color: var(--red);
  font-size: 0.875rem;
  margin-bottom: 16px;
}

/* ── Filters ── */
.filters {
  display: flex;
  gap: 6px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.filter-btn {
  font-size: 0.8rem;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 5px 14px;
  border-radius: 100px;
  border: 1px solid var(--border);
  color: var(--text-muted);
  transition: all 0.15s;
}

.filter-btn:hover {
  border-color: var(--text-muted);
  color: var(--text);
}

.filter-btn.active {
  background: var(--accent);
  border-color: var(--accent);
  color: #000;
}

.clear-btn {
  margin-left: auto;
  color: var(--red);
  border-color: rgba(255, 92, 92, 0.3);
}

.clear-btn:hover {
  background: rgba(255, 92, 92, 0.1);
  border-color: var(--red);
  color: var(--red);
}

/* ── Loading ── */
.loading {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 32px;
  justify-content: center;
  color: var(--text-muted);
  font-size: 0.875rem;
}

.spinner {
  width: 20px;
  height: 20px;
  border: 2px solid var(--border);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

/* ── Empty ── */
.empty {
  text-align: center;
  padding: 64px 16px;
  color: var(--text-muted);
}

.empty-icon {
  display: flex;
  justify-content: center;
  margin-bottom: 12px;
  opacity: 0.3;
}

/* ── Todo List ── */
.todo-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.todo-item {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 14px 16px;
  display: flex;
  align-items: flex-start;
  gap: 12px;
  transition: all 0.2s;
}

.todo-item:hover {
  border-color: #3a3a3a;
}

.todo-item.completed {
  opacity: 0.55;
}

.todo-item.deleting {
  opacity: 0;
  transform: translateX(20px);
}

/* ── Checkbox ── */
.check-btn {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 2px solid var(--border);
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  margin-top: 1px;
}

.check-btn:hover {
  border-color: var(--accent);
}

.check-btn.checked {
  background: var(--accent);
  border-color: var(--accent);
  color: #000;
}

/* ── Todo Content ── */
.todo-content {
  flex: 1;
  min-width: 0;
  cursor: text;
}

.todo-title {
  display: block;
  font-size: 0.9375rem;
  font-weight: 400;
  color: var(--text);
  transition: all 0.2s;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.completed .todo-title {
  text-decoration: line-through;
  color: var(--text-muted);
}

.todo-desc {
  display: block;
  font-size: 0.8125rem;
  color: var(--text-muted);
  margin-top: 3px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.todo-date {
  display: block;
  font-size: 0.725rem;
  color: var(--text-faint);
  margin-top: 5px;
}

/* ── Actions ── */
.todo-actions {
  display: flex;
  gap: 4px;
  opacity: 0;
  transition: opacity 0.15s;
  flex-shrink: 0;
}

.todo-item:hover .todo-actions {
  opacity: 1;
}

.action-btn {
  width: 30px;
  height: 30px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.15s;
  color: var(--text-muted);
}

.action-btn.edit:hover {
  background: var(--accent-dim);
  color: var(--accent);
}

.action-btn.delete:hover {
  background: rgba(255, 92, 92, 0.12);
  color: var(--red);
}

/* ── Edit Mode ── */
.edit-mode {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.edit-input {
  background: var(--surface-2);
  border: 1px solid var(--accent);
  border-radius: 8px;
  color: var(--text);
  font-size: 0.9375rem;
  padding: 8px 10px;
  width: 100%;
}

.edit-desc {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 8px;
  color: var(--text-muted);
  font-size: 0.8125rem;
  padding: 8px 10px;
  width: 100%;
  resize: none;
}

.edit-desc:focus { border-color: var(--border); color: var(--text); }

.edit-actions {
  display: flex;
  gap: 8px;
}

.btn-save {
  font-size: 0.8125rem;
  font-weight: 600;
  background: var(--accent);
  color: #000;
  padding: 5px 14px;
  border-radius: 6px;
  transition: background 0.15s;
}

.btn-save:hover { background: #d9ff3f; }

.btn-cancel {
  font-size: 0.8125rem;
  color: var(--text-muted);
  padding: 5px 14px;
  border-radius: 6px;
  border: 1px solid var(--border);
  transition: all 0.15s;
}

.btn-cancel:hover { color: var(--text); border-color: var(--text-muted); }

/* ── Footer ── */
.footer {
  margin-top: 48px;
  text-align: center;
  font-size: 0.75rem;
  color: var(--text-faint);
  letter-spacing: 0.04em;
}

/* ── Transitions ── */
.list-enter-active,
.list-leave-active {
  transition: all 0.25s ease;
}

.list-enter-from {
  opacity: 0;
  transform: translateY(-10px);
}

.list-leave-to {
  opacity: 0;
  transform: translateX(20px);
}

.list-move {
  transition: transform 0.25s ease;
}

.slide-down-enter-active,
.slide-down-leave-active {
  transition: all 0.2s ease;
  overflow: hidden;
}

.slide-down-enter-from,
.slide-down-leave-to {
  opacity: 0;
  max-height: 0;
  margin-top: 0;
}

.slide-down-enter-to,
.slide-down-leave-from {
  max-height: 100px;
}

.fade-enter-active,
.fade-leave-active { transition: opacity 0.2s; }
.fade-enter-from,
.fade-leave-to { opacity: 0; }
</style>