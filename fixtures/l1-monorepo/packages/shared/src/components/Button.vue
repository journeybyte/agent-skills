<script setup>
// 跨包共享按钮：props 命名与各业务包保持一致
defineProps({
  type: { type: String, default: 'default' },
})
</script>

<template>
  <button class="button" :data-type="type"><slot /></button>
</template>
