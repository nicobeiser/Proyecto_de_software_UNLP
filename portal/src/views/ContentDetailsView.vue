<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const newsItem = ref({
  title: '',
  publishDate: '',
  author: '',
  summary: '',
  content: '',
})

const route = useRoute()

onMounted(() => {
  const { author, publishDate, summary, content } = route.query

  newsItem.value = {
    title: decodeURIComponent(route.params.title || ''),
    author: author || '',
    publishDate: publishDate || '',
    summary: summary || '',
    content: content || '',
  }
})
</script>

<template>
  <div class="news-detail container py-5">
    <div class="row justify-content-center">
      <div class="col-md-10">
        <!-- Header Section -->
        <header class="mb-4">
          <h1 class="display-5 text-secondary mb-3">
            {{ newsItem.title }}
          </h1>

          <!-- Metadata -->
          <div class="d-flex justify-content-between align-items-center mb-3">
            <div class="text-muted">
              <span>
                <i class="bi bi-calendar me-2"></i>
                {{
                  newsItem.publishDate
                    ? new Date(newsItem.publishDate).toLocaleDateString('es-ES', {
                        day: 'numeric',
                        month: 'long',
                        year: 'numeric',
                      })
                    : 'Fecha no disponible'
                }}
              </span>
              <span v-if="newsItem.author" class="ms-3">
                <i class="bi bi-person me-2"></i>
                {{ newsItem.author }}
              </span>
            </div>
          </div>
        </header>

        <!-- Summary -->
        <section v-if="newsItem.summary" class="mb-4">
          <p class="lead text-muted">
            {{ newsItem.summary }}
          </p>
        </section>

        <!-- Content -->
        <article class="news-content">
          <div v-html="newsItem.content"></div>
        </article>

        <!-- Back to News List -->
        <div class="mt-5 text-center">
          <router-link to="/" class="btn btn-outline-secondary">
            Volver al listado de noticias
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>
