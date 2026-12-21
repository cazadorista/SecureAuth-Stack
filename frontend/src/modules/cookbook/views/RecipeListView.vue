<template>
  <div style="padding: 20px; background: #292825;">
    <h1>Książka Kucharska (Cookbook)</h1>
    <p>Jesteś na subdomenie: {{ hostname }}</p>
  </div>
</template>

<script setup lang="ts">
const hostname = window.location.hostname
</script>