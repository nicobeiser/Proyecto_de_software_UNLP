<template>
  <div class="container">
    <!-- Filtros -->
    <div class="row mb-4">
      <div class="col-md-4">
        <label for="authorFilter" class="form-label">Autor</label>
        <input
          type="text"
          id="authorFilter"
          class="form-control"
          v-model="filters.author"
          placeholder="Filtrar por autor"
        />
      </div>
      <div class="col-md-4">
        <label for="publishedFrom" class="form-label">Publicado desde</label>
        <input
          type="datetime-local"
          id="publishedFrom"
          class="form-control"
          v-model="filters.publishedFrom"
        />
      </div>
      <div class="col-md-4">
        <label for="publishedTo" class="form-label">Publicado hasta</label>
        <input
          type="datetime-local"
          id="publishedTo"
          class="form-control"
          v-model="filters.publishedTo"
        />
      </div>
    </div>
    <div class="row mb-4">
      <div class="col-md-4">
        <label for="per_page" class="form-label">Resultados por página</label>
        <select id="per_page" class="form-select" v-model.number="filters.per_page">
          <option :value="5">5</option>
          <option :value="10">10</option>
          <option :value="20">20</option>
          <option :value="50">50</option>
        </select>
      </div>
      <div class="col-md-8 d-flex align-items-end">
        <button class="btn btn-primary me-2" @click="applyFilters">Aplicar Filtros</button>
        <button class="btn btn-secondary" @click="resetFilters">Limpiar Filtros</button>
      </div>
    </div>

    <div v-if="!loading && content.length" class="row gy-4">
      <div class="col-12" v-for="item in content" :key="item.id">
        <div class="card shadow-sm">
          <div class="card-header bg-primary text-white">
            <h5 class="card-title mb-0">{{ item.title }}</h5>
          </div>
          <div class="card-body">
            <p class="card-text text-muted">
              <strong>Autor:</strong> {{ item.author }} | <strong>Publicado el:</strong>
              {{ formatDate(item.published_at) }}
            </p>
            <p class="card-text">{{ item.summary }}</p>
          </div>
          <div class="card-footer">
            <button @click="goToNewsDetail(item)" class="btn btn-outline-primary btn-sm">
              Ver más
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Mensajes de estado -->
    <div v-if="!loading && !content.length" class="text-center text-muted my-5">
      No hay noticias para mostrar
    </div>

    <div v-if="loading" class="text-center my-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Cargando...</span>
      </div>
    </div>

    <!-- Paginación -->
    <nav v-if="content.length" class="mt-4">
      <ul class="pagination justify-content-center">
        <li class="page-item" :class="{ disabled: currentPage === 1 }">
          <button class="page-link" @click="changePage(currentPage - 1)">Anterior</button>
        </li>
        <li class="page-item" :class="{ disabled: currentPage === maxPage }">
          <button class="page-link" @click="changePage(currentPage + 1)">Próximo</button>
        </li>
      </ul>
    </nav>
    <p class="text-center text-muted">Página {{ currentPage }} de {{ maxPage }}</p>
  </div>
</template>

<script setup>
import { useContentStore } from '@/stores/contentStore'
import { storeToRefs } from 'pinia'
import { reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const store = useContentStore()
const { content, currentPage, loading, maxPage } = storeToRefs(store)

// Estado de filtros reactivo
const filters = reactive({
  author: '',
  publishedFrom: '',
  publishedTo: '',
  per_page: 10,
})

// Formatear fecha
const formatDate = (dateString) => {
  if (!dateString) return ''
  return new Date(dateString).toLocaleString()
}

// Procesar filtros
const processFilters = () => {
  const params = { ...filters }

  // Convertir fechas a formato ISO
  if (params.publishedFrom) {
    try {
      params.published_from = new Date(params.publishedFrom).toISOString()
      delete params.publishedFrom
    } catch (e) {
      console.error(e)
    }
  }

  if (params.publishedTo) {
    try {
      params.published_to = new Date(params.publishedTo).toISOString()
      delete params.publishedTo
    } catch (e) {
      console.error(e)
    }
  }

  return params
}

// Aplicar filtros
const applyFilters = () => {
  const params = processFilters()
  store.loadContent(1, params)
}

// Resetear filtros
const resetFilters = () => {
  filters.author = ''
  filters.publishedFrom = ''
  filters.publishedTo = ''
  filters.per_page = 10

  store.loadContent(1)
}

// Cambiar página
const changePage = (page) => {
  const params = processFilters()
  store.loadContent(page, params)
}

const goToNewsDetail = (news) => {
  router.push({
    name: 'NewsDetail',
    params: {
      title: encodeURIComponent(news.title),
    },
    query: {
      author: news.author,
      publishDate: news.published_at,
      summary: news.summary || '',
      content: news.content,
    },
  })
}

// Cargar contenido al montar
onMounted(() => {
  store.loadContent(1)
})
</script>
