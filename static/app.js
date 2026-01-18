/**
 * Todo App - Frontend JavaScript
 */

const API_URL = 'http://localhost:8000';

// DOM Elements
const addForm = document.getElementById('addForm');
const todoInput = document.getElementById('todoInput');
const descInput = document.getElementById('descInput');
const todoList = document.getElementById('todoList');
const emptyState = document.getElementById('emptyState');
const loading = document.getElementById('loading');
const totalCount = document.getElementById('totalCount');
const pendingCount = document.getElementById('pendingCount');
const completedCount = document.getElementById('completedCount');
const filterTabs = document.querySelectorAll('.tab');
const editModal = document.getElementById('editModal');
const editForm = document.getElementById('editForm');
const editId = document.getElementById('editId');
const editTitle = document.getElementById('editTitle');
const editDesc = document.getElementById('editDesc');
const modalClose = document.getElementById('modalClose');
const btnCancel = document.getElementById('btnCancel');
const toastContainer = document.getElementById('toastContainer');

// State
let todos = [];
let currentFilter = 'all';

// ========================================
// API Functions
// ========================================

async function fetchTodos() {
    try {
        const response = await fetch(`${API_URL}/todos`);
        if (!response.ok) throw new Error('Failed to fetch todos');
        todos = await response.json();
        renderTodos();
        updateStats();
    } catch (error) {
        showToast('Failed to load todos', 'error');
        console.error(error);
    } finally {
        loading.style.display = 'none';
    }
}

async function createTodo(title, description) {
    try {
        const response = await fetch(`${API_URL}/todos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title, description: description || null })
        });
        if (!response.ok) throw new Error('Failed to create todo');
        const newTodo = await response.json();
        todos.unshift(newTodo);
        renderTodos();
        updateStats();
        showToast('Todo added!', 'success');
        return true;
    } catch (error) {
        showToast('Failed to add todo', 'error');
        console.error(error);
        return false;
    }
}

async function updateTodo(id, data) {
    try {
        const response = await fetch(`${API_URL}/todos/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error('Failed to update todo');
        const updatedTodo = await response.json();
        const index = todos.findIndex(t => t.id === id);
        if (index !== -1) {
            todos[index] = updatedTodo;
            renderTodos();
            updateStats();
        }
        return true;
    } catch (error) {
        showToast('Failed to update todo', 'error');
        console.error(error);
        return false;
    }
}

async function deleteTodo(id) {
    try {
        const response = await fetch(`${API_URL}/todos/${id}`, {
            method: 'DELETE'
        });
        if (!response.ok) throw new Error('Failed to delete todo');
        todos = todos.filter(t => t.id !== id);
        renderTodos();
        updateStats();
        showToast('Todo deleted', 'success');
    } catch (error) {
        showToast('Failed to delete todo', 'error');
        console.error(error);
    }
}

async function toggleTodo(id) {
    try {
        const response = await fetch(`${API_URL}/todos/${id}/toggle`, {
            method: 'PATCH'
        });
        if (!response.ok) throw new Error('Failed to toggle todo');
        const updatedTodo = await response.json();
        const index = todos.findIndex(t => t.id === id);
        if (index !== -1) {
            todos[index] = updatedTodo;
            renderTodos();
            updateStats();
        }
        const status = updatedTodo.completed ? 'completed' : 'pending';
        showToast(`Marked as ${status}`, 'success');
    } catch (error) {
        showToast('Failed to update todo', 'error');
        console.error(error);
    }
}

// ========================================
// Render Functions
// ========================================

function renderTodos() {
    const filtered = filterTodos(todos);
    
    if (filtered.length === 0) {
        todoList.innerHTML = '';
        emptyState.style.display = 'block';
        return;
    }
    
    emptyState.style.display = 'none';
    
    todoList.innerHTML = filtered.map(todo => `
        <div class="todo-item ${todo.completed ? 'completed' : ''}" data-id="${todo.id}">
            <label class="todo-checkbox">
                <input type="checkbox" ${todo.completed ? 'checked' : ''} onchange="toggleTodo(${todo.id})">
                <span class="checkmark"></span>
            </label>
            <div class="todo-content">
                <div class="todo-title">${escapeHtml(todo.title)}</div>
                ${todo.description ? `<div class="todo-desc">${escapeHtml(todo.description)}</div>` : ''}
            </div>
            <div class="todo-actions">
                <button class="btn-action edit" onclick="openEditModal(${todo.id})" title="Edit">✏️</button>
                <button class="btn-action delete" onclick="deleteTodo(${todo.id})" title="Delete">🗑️</button>
            </div>
        </div>
    `).join('');
}

function filterTodos(todos) {
    switch (currentFilter) {
        case 'pending':
            return todos.filter(t => !t.completed);
        case 'completed':
            return todos.filter(t => t.completed);
        default:
            return todos;
    }
}

function updateStats() {
    const total = todos.length;
    const completed = todos.filter(t => t.completed).length;
    const pending = total - completed;
    
    totalCount.textContent = total;
    pendingCount.textContent = pending;
    completedCount.textContent = completed;
}

// ========================================
// Modal Functions
// ========================================

function openEditModal(id) {
    const todo = todos.find(t => t.id === id);
    if (!todo) return;
    
    editId.value = todo.id;
    editTitle.value = todo.title;
    editDesc.value = todo.description || '';
    editModal.classList.add('active');
    editTitle.focus();
}

function closeEditModal() {
    editModal.classList.remove('active');
    editForm.reset();
}

// ========================================
// Toast Notifications
// ========================================

function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icons = {
        success: '✅',
        error: '❌',
        info: 'ℹ️'
    };
    
    toast.innerHTML = `
        <span class="toast-icon">${icons[type]}</span>
        <span class="toast-message">${escapeHtml(message)}</span>
    `;
    
    toastContainer.appendChild(toast);
    
    setTimeout(() => {
        toast.classList.add('hiding');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// ========================================
// Utility Functions
// ========================================

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ========================================
// Event Listeners
// ========================================

// Add form submission
addForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const title = todoInput.value.trim();
    const description = descInput.value.trim();
    
    if (!title) return;
    
    const success = await createTodo(title, description);
    if (success) {
        todoInput.value = '';
        descInput.value = '';
        todoInput.focus();
    }
});

// Filter tabs
filterTabs.forEach(tab => {
    tab.addEventListener('click', () => {
        filterTabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        currentFilter = tab.dataset.filter;
        renderTodos();
    });
});

// Edit form submission
editForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = parseInt(editId.value);
    const title = editTitle.value.trim();
    const description = editDesc.value.trim();
    
    if (!title) return;
    
    const success = await updateTodo(id, { title, description: description || null });
    if (success) {
        closeEditModal();
        showToast('Todo updated!', 'success');
    }
});

// Modal close
modalClose.addEventListener('click', closeEditModal);
btnCancel.addEventListener('click', closeEditModal);
editModal.querySelector('.modal-backdrop').addEventListener('click', closeEditModal);

// Escape key to close modal
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && editModal.classList.contains('active')) {
        closeEditModal();
    }
});

// ========================================
// Initialize
// ========================================

fetchTodos();
