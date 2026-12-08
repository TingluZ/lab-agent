<template>
  <div style="width: 50%">
    <el-card>
      <template #header>
        <div style="font-size: 16px; font-weight: bold">
          <span>User Information</span>
        </div>
      </template>

      <el-form
        ref="formRef"
        :rules="rules"
        :model="form"
        label-width="100px"
        style="width: 100%; padding-right: 50px"
        v-loading="loading"
      >
        <el-form-item label="User Name">
          <el-input disabled v-model="form.username" placeholder="Please input user name" />
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { getUserInfo } from '@/api/user'
import { ref, reactive, onMounted } from 'vue'

const loading = ref(false)

const form = reactive({
  username: '',
  name: '',
  role: '',
  email: '',
  phone: '',
  avatar: ''
})

const rules = {
  name: [{ required: true, message: 'Please input name', trigger: 'blur' }],
  email: [{ type: 'email', message: 'Wrong email format', trigger: 'blur' }],
  phone: [
    { pattern: /^(?:0|\+44)(?:\s*\d){9,10}$/, message: 'Wrong phone format', trigger: 'blur' }
  ]
}

const loadUserInfo = async () => {
  loading.value = true
  try {
    const res = await getUserInfo()
    if (res.code === 200) {
      Object.assign(form, res.data)
    }
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadUserInfo()
})
</script>

<style scoped></style>
