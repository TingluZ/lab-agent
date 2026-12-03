<template>
  <div class="register-container">
    <div class="register-box">
      <h1 style="text-align: center; margin-bottom: 20px">
        Welcome to Register the Lab Appointment System
      </h1>
      <el-form :model="form" label-width="auto" style="max-width: 600px">
        <el-form-item>
          <el-input
            size="large"
            v-model="form.username"
            placeholder="Please enter account name"
            prefix-icon="User"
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
        <el-form-item>
          <el-input
            type="password"
            size="large"
            v-model="form.confirmpassword"
            placeholder="Please confirm password"
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>
        <div>
          <el-button size="large" type="primary" style="width: 100%">Register</el-button>
          <div style="text-align: right; margin-top: 20px">
            Already have account? Please
            <a style="color: var(--el-color-primary)" href="/login">login</a>
          </div>
        </div>
      </el-form>
    </div>
  </div>
</template>

<style scoped>
.register-container {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}
.register-box {
  width: 450px;
  border-radius: 8px;
  box-shadow: 0 8px 12px rgba(0, 0, 0, 0.1);
  padding: 30px;
  text-align: center;
  background-color: white;
}
</style>

<script setup>
import { reactive } from 'vue'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const form = reactive({
  username: '',
  password: '',
  confirmpassword: ''
})
</script>
