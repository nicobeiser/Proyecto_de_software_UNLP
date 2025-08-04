<template>
  <header>PORTAL WEB DE CEDICA</header>
  <RouterView style="margin: 0 1rem" />
  <!-- Footer -->
  <footer class="bg-dark text-white py-4">
    <div class="container text-center">
      <p class="mb-0">&copy; 2024 CEDICA. Grupo 39.</p>
    </div>
  </footer>
</template>

<style scoped>
header {
  background-color: #333;
  color: white;
  padding: 1rem;
  margin-bottom: 2rem;
}

footer {
  margin-top: 2rem;
  background-color: #333;
  color: white;
  padding: 1rem;
}
</style>
