import { defineStore } from 'pinia'
import axios from 'axios'

export const useIssuesStore = defineStore('contact', {
  state: () => ({
    loading: false,
    msg: '',
    error: null,
  }),
  actions: {
    async postContactForm(data) {
      try {
        this.loading = true
        this.msg = ''
        this.error = null
        const response = await axios.post(`${import.meta.env.VITE_API_URL}/messages/`, data, {
          headers: {
            'Content-Type': 'application/json',
          },
        })
        if (response.status === 201) {
          this.msg = 'Formulario enviado con éxito'
        }
      } catch (error) {
        console.log({ error })
        error.response
          ? (this.error = error.response.data.message)
          : (this.error = 'Ocurrió un error al enviar el formulario')
      } finally {
        this.loading = false
      }
    },
  },
})
