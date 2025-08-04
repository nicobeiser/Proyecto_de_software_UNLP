import { defineStore } from 'pinia'
import axios from 'axios'

export const useContentStore = defineStore('content', {
  state: () => ({
    content: [],
    currentPage: 1,
    loading: false,
    error: null,
    maxPage: 1,
  }),
  actions: {
    async loadContent(page = 1, filters = {}) {
      try {
        // Establecer página actual
        this.currentPage = page

        // Iniciar estado de carga
        this.loading = true
        this.error = null
        this.content = []

        // Preparar parámetros con valores por defecto
        const params = {
          page: page,
          per_page: 10, // Valor por defecto
          ...filters, // Sobreescribir con filtros proporcionados
        }

        // Realizar solicitud
        const response = await axios.get(
          `${import.meta.env.VITE_API_URL}/articles/${this.currentPage}`,
          {
            params: params,
          },
        )

        // Verificar respuesta
        if (response.status === 200) {
          this.content = response.data.contents
          this.maxPage = response.data.max_page
        }
      } catch (error) {
        console.error('Error en loadContent:', error)

        // Manejo de errores más detallado
        if (error.response) {
          // El servidor respondió con un código de estado fuera del rango 2xx
          this.error = error.response.data.message || 'Algo salió mal.'
        } else if (error.request) {
          // La solicitud fue hecha pero no se recibió respuesta
          this.error = 'No se pudo conectar con el servidor.'
        } else {
          // Algo sucedió al configurar la solicitud
          this.error = 'Error al procesar la solicitud.'
        }
      } finally {
        // Finalizar estado de carga
        this.loading = false
      }
    },
  },
})
