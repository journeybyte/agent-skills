<script setup>
// 图标按钮：包内复用 Button，用于触发包级组件领域判定
import Button from './Button.vue'

defineProps({
  icon: { type: String, required: true },
})
</script>

<template>
  <Button class="icon-button"><slot name="icon">{{ icon }}</slot></Button>
</template>
