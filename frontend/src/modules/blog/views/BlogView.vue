<template>
  <div style="padding: 20px; background: #232124;">
    <h1>Blog (Blog)</h1>
    <p>Jesteś na subdomenie: {{ hostname }}</p>
  </div>
</template>

<script setup lang="ts">
const hostname = window.location.hostname
</script>