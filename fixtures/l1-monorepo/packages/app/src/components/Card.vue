<script setup>
// 包内卡片组件：只负责布局，不含业务逻辑
defineProps({
  title: { type: String, default: '' },
})
</script>

<template>
  <section class="card" :data-title="title"><slot /></section>
</template>
