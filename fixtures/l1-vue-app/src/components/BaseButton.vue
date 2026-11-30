<script setup>
// 基础按钮组件：props 与事件命名沿用项目约定
defineProps({
  type: { type: String, default: 'default' },
})
</script>

<template>
  <button class="base-button" :data-type="type"><slot /></button>
</template>
