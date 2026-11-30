<script setup>
// 示例页面：仅用于触发组件与接口约定领域识别
import BaseButton from './components/BaseButton.vue'
import { request } from './api/request'

const load = async () => {
  await request.get('/api/profile')
}
</script>

<template>
  <BaseButton @click="load">加载</BaseButton>
</template>
