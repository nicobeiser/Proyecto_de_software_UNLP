<script setup>
import AboutInfo from '../components/AboutInfo.vue';
import ContentComponent from '../components/ContentComponent.vue';
import ContactComponent from '../components/ContactComponent.vue';
</script>

<template>
  <!-- Navbar -->
  <nav class="navbar navbar-expand-lg navbar-light bg-white shadow-sm">
    <div class="container">
      <a class="navbar-brand d-flex align-items-center" href="#">
        <img src="../../public/cedica-logo.jpg" alt="Logo CEDICA" height="50" class="me-2" />
        <span class="fw-bold text-secondary">CEDICA</span>
      </a>
      <button
        class="navbar-toggler"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#navbarNav"
        aria-controls="navbarNav"
        aria-expanded="false"
        aria-label="Toggle navigation"
      >
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav ms-auto">
          <li class="nav-item">
            <a class="nav-link text-secondary" href="#about">Acerca de</a>
          </li>
          <li class="nav-item">
            <a class="nav-link text-secondary" href="#news">Noticias</a>
          </li>
          <li class="nav-item">
            <a class="nav-link text-secondary" href="#contact">Contacto</a>
          </li>
        </ul>
      </div>
    </div>
  </nav>

  <!-- Hero Section -->
  <header class="bg-light text-center py-5">
    <div class="container">
      <h1 class="display-4 text-secondary">Bienvenido a CEDICA</h1>
      <p class="lead text-muted">
        Centro de Equinoterapia con más de 30 años transformando vidas.
      </p>
    
    </div>
  </header>

  <!-- About Section -->
  <section id="about" class="py-5 bg-white">
    <div class="container">
      <h2 class="text-center text-secondary">Acerca de Nosotros</h2>
      <p class="text-center text-muted mb-5">
        Aprende más sobre nuestro trabajo, nuestra misión y cómo ayudamos a la comunidad.
      </p>
      <div class="row">
        <div class="col-md-12">
          <AboutInfo />
        </div>
      </div>
    </div>
  </section>

  <!-- News Section -->
  <section id="news" class="py-5 bg-light">
    <div class="container">
      <h2 class="text-center text-secondary">Noticias</h2>
      <p class="text-center text-muted mb-5">
        Descubre las últimas novedades y eventos de nuestro centro.
      </p>
      <div class="row justify-content-center">
        <ContentComponent />
      </div>
    </div>
  </section>

  <!-- Contact Section -->
  <section id="contact" class="py-5 bg-white">
    <div class="container">
      <h2 class="text-center text-secondary">Contacto</h2>
      <p class="text-center text-muted mb-5">
        Estamos aquí para responder tus preguntas o colaborar contigo.
      </p>
      <div class="row justify-content-center">
        <div class="col-md-8">
          <ContactComponent />
        </div>
      </div>
    </div>
  </section>

  
</template>
