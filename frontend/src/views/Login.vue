<template>
  <div class="login-container">
    <div class="login-box">
      <h1 style="text-align: center">Lab Appointment System</h1>
      <div style="margin-top: 5px; margin-bottom: 30px">
        Intelligent Appointment System based on AI Agent
      </div>
      <el-form :model="form" label-width="auto" style="max-width: 600px">
        <el-form-item>
          <el-input
            size="large"
            v-model="form.username"
            placeholder="Please enter account name"
            :prefix-icon="User"
          />
        </el-form-item>
        <el-form-item>
          <el-input
            type="password"
            size="large"
            v-model="form.password"
            placeholder="Please enter password"
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>
        <div>
          <el-button
            size="large"
            type="primary"
            style="width: 100%"
            @click="login"
            :loading="loadingValue"
            >Login</el-button
          >
          <div style="text-align: right; margin-top: 20px">
            No account? Please
            <a style="color: var(--el-color-primary)" href="/register">register</a>
          </div>
        </div>
      </el-form>
    </div>
  </div>
</template>

<style scoped>
.login-container {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}
.login-box {
  width: 450px;
  border-radius: 8px;
  box-shadow: 0 8px 12px rgba(0, 0, 0, 0.1);
  padding: 30px;
  text-align: center;
  background-color: white;
}
</style>

<script setup>
import router from '@/router'
import { reactive, ref } from 'vue'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { loginApi } from '@/api/auth'
import { useUser } from '@/utils/user'

const { saveLoginData } = useUser()

const form = reactive({
  username: '',
  password: ''
})

const loadingValue = ref(false)

const login = async () => {
  loadingValue.value = true
  const res = await loginApi(form)
  loadingValue.value = false
  if (res.code === 200) {
    saveLoginData(res.data)
    ElMessage.success('Login successfully')
    router.push('/manager/home')
  }
}
</script>
