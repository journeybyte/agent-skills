<script setup>
// 示例页面：跨包复用 shared 的 Button，并使用本包 Card，用于触发各包组件领域识别
import Card from './components/Card.vue'
import Button from '@l1/shared/components/Button.vue'

const items = ['a', 'b']
</script>

<template>
  <Card v-for="item in items" :key="item">
    <Button>{{ item }}</Button>
  </Card>
</template>
