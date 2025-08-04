<template>
  <div class="container py-5">
    <div v-if="issuesStore.msg" class="alert alert-success mt-4" role="alert">
      {{ issuesStore.msg }}
    </div>
    <div v-if="issuesStore.error" class="alert alert-danger mt-4" role="alert">
      {{ issuesStore.error }}
    </div>
    <form @submit.prevent="handleSubmit" class="mx-auto">
      <div class="mb-3">
        <label for="name" class="form-label">Nombre completo:</label>
        <input
          type="text"
          id="name"
          v-model="name"
          class="form-control"
          :class="{ 'is-invalid': errors.name }"
          placeholder="Ingresa tu nombre completo"
        />
        <div v-if="errors.name" class="invalid-feedback">{{ errors.name }}</div>
      </div>

      <div class="mb-3">
        <label for="email" class="form-label">Correo electrónico:</label>
        <input
          type="email"
          id="email"
          v-model="email"
          class="form-control"
          :class="{ 'is-invalid': errors.email }"
          placeholder="Ingresa tu correo electrónico"
        />
        <div v-if="errors.email" class="invalid-feedback">{{ errors.email }}</div>
      </div>

      <div class="mb-3">
        <label for="message" class="form-label">Mensaje:</label>
        <textarea
          id="message"
          v-model="message"
          class="form-control"
          :class="{ 'is-invalid': errors.message }"
          placeholder="Escribe tu mensaje"
          rows="4"
        ></textarea>
        <div v-if="errors.message" class="invalid-feedback">{{ errors.message }}</div>
        <p class="text-muted">Máximo 500 caracteres.</p>
      </div>

      <div class="mb-3">
        <div ref="recaptchaRef" class="g-recaptcha" :data-sitekey="recaptchaSiteKey"></div>
        <div v-if="captchaError" class="text-danger">
          {{ captchaError }}
        </div>
      </div>

      <div class="d-grid gap-2">
        <button type="submit" class="btn btn-primary" :disabled="loading">
          {{ loading ? 'Enviando...' : 'Enviar' }}
        </button>
      </div>
    </form>
  </div>
</template>

<script>
import { ref, reactive, toRefs, onMounted } from 'vue'
import { useIssuesStore } from '../stores/issuesStore'

export default {
  setup() {
    const issuesStore = useIssuesStore()
    const recaptchaSiteKey = '6LdH34MqAAAAAGCdIXMqpM-fffWd-F4eczsVMtBt'
    const recaptchaRef = ref(null)
    const captchaError = ref('')

    const form = reactive({
      name: '',
      email: '',
      message: '',
    })

    const errors = reactive({})
    const { loading } = issuesStore

    const validateForm = () => {
      errors.name = form.name ? '' : 'El nombre es obligatorio.'
      errors.email = form.email
        ? /\S+@\S+\.\S+/.test(form.email)
          ? ''
          : 'El formato del correo no es válido.'
        : 'El correo es obligatorio.'
      errors.message = form.message ? '' : 'El mensaje es obligatorio.'

      return !Object.values(errors).some((error) => error !== '')
    }

    const loadRecaptcha = () => {
      return new Promise((resolve, reject) => {
        // Verificar si ya está cargado
        if (window.grecaptcha) {
          resolve()
          return
        }

        const script = document.createElement('script')
        script.src = 'https://www.google.com/recaptcha/api.js'
        script.async = true
        script.defer = true

        script.onload = () => {
          console.log('reCAPTCHA script loaded')
          resolve()
        }

        script.onerror = (error) => {
          console.error('reCAPTCHA script load error:', error)
          reject(new Error('Failed to load reCAPTCHA script'))
        }

        document.head.appendChild(script)
      })
    }

    const handleSubmit = async () => {
      // Resetear error de captcha
      captchaError.value = ''

      // Validar campos del formulario
      if (!validateForm()) {
        return
      }

      // Verificar reCAPTCHA
      const recaptchaResponse = window.grecaptcha.getResponse()
      if (!recaptchaResponse) {
        captchaError.value = 'Por favor, complete el reCAPTCHA'
        return
      }

      try {
        // Agregar la respuesta del reCAPTCHA a los datos del formulario
        const dataWithCaptcha = {
          ...form,
          'g-recaptcha-response': recaptchaResponse,
        }

        // Enviar al backend
        await issuesStore.postContactForm(dataWithCaptcha)

        // Limpiar el formulario si todo salió bien
        if (!issuesStore.error) {
          form.name = ''
          form.email = ''
          form.message = ''

          // Resetear reCAPTCHA
          window.grecaptcha.reset()
        }
      } catch (err) {
        console.error('Error al enviar el formulario:', err)
        issuesStore.error = 'Error al enviar el formulario.'
      }
    }

    onMounted(() => {
      loadRecaptcha()
    })

    return {
      ...toRefs(form),
      errors,
      handleSubmit,
      loading,
      issuesStore,
      recaptchaSiteKey,
      recaptchaRef,
      captchaError,
    }
  },
}
</script>
