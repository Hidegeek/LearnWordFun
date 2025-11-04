<template>
  <div class="container">
    <h1>📘 单词书管理</h1>
    <div class="manager">
      <!-- 左侧：单词书列表 -->
      <div class="sidebar">
        <h2>单词书列表</h2>
        <ul>
          <li v-for="book in books" :key="book.id"
              @click="selectBook(book)"
              :class="{active: book.id === selectedBook?.id}">
            {{ book.title }}
            <button class="del-btn" @click.stop="deleteBook(book.id)">🗑</button>
          </li>
        </ul>

        <input v-model="newBookTitle" placeholder="新建单词书标题" />
        <button @click="createBook">添加单词书</button>
      </div>

      <!-- 右侧：单词管理 -->
      <div class="content" v-if="selectedBook">
        <h2>{{ selectedBook.title }}</h2>

        <table>
          <thead>
            <tr>
              <th>单词</th>
              <th>释义</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="word in words" :key="word.id">
              <td>{{ word.word }}</td>
              <td>{{ word.meaning }}</td>
              <td>
                <button class="del-btn" @click="deleteWord(word.id)">删除</button>
              </td>
            </tr>
          </tbody>
        </table>

        <div class="add-word">
          <input v-model="newWord.word" placeholder="单词" />
          <input v-model="newWord.meaning" placeholder="释义" />
          <button @click="addWord">添加单词</button>
        </div>
      </div>

      <div v-else class="content empty">
        <p>👈 请选择或创建一个单词书</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from "../api";

const books = ref([])
const selectedBook = ref(null)
const words = ref([])
const newBookTitle = ref('')
const newWord = ref({ word: '', meaning: '' })

// 加载所有单词书
async function loadBooks() {
  const res = await api.get('/wordbook')
  books.value = res.data.data
}

// 选择单词书
async function selectBook(book) {
  selectedBook.value = book
  const res = await api.get(`/wordbook/${book.id}/words`)
  words.value = res.data
}

// 创建单词书
async function createBook() {
  if (!newBookTitle.value) return
  const res = await api.post('/wordbook/wordbooks', { title: newBookTitle.value })
  books.value.push(res.data.data)
  newBookTitle.value = ''
}

// 删除单词书
async function deleteBook(id) {
  await api.delete(`/wordbook/wordbooks/${id}`)
  books.value = books.value.filter(b => b.id !== id)
  if (selectedBook.value?.id === id) {
    selectedBook.value = null
    words.value = []
  }
}

// 添加单词
async function addWord() {
  if (!selectedBook.value || !newWord.value.word) return
  const res = await api.post(`/wordbook/${selectedBook.value.id}/words`, newWord.value)
  words.value.push(res.data)
  newWord.value = { word: '', meaning: '' }
}

// 删除单词
async function deleteWord(id) {
  await api.delete(`/words/${id}`)
  words.value = words.value.filter(w => w.id !== id)
}

onMounted(loadBooks)
</script>

<style scoped>
.container {
  max-width: 1000px;
  margin: 40px auto;
  font-family: 'Segoe UI', sans-serif;
}

.manager {
  display: flex;
  gap: 20px;
}

.sidebar {
  width: 250px;
  border-right: 1px solid #ddd;
  padding-right: 10px;
}

.sidebar ul {
  list-style: none;
  padding: 0;
}

.sidebar li {
  padding: 6px 10px;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
}

.sidebar li.active {
  background: #0078d4;
  color: white;
  border-radius: 4px;
}

.del-btn {
  background: transparent;
  border: none;
  color: red;
  cursor: pointer;
}

.content {
  flex: 1;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 10px;
}

th, td {
  border: 1px solid #ddd;
  padding: 8px;
}

.add-word {
  margin-top: 10px;
}

.add-word input {
  margin-right: 8px;
}
</style>
