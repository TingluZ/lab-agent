<template>
  <div class="common-layout">
    <el-container style="min-height: 100vh">
      <el-header style="display: flex; border-bottom: 1px solid #eee; background-color: #fff">
        <div
          style="flex: 1; display: flex; align-items: center; font-size: 24px; font-weight: bold"
        >
          <img style="width: 40px" src="@/assets/imgs/logo.png" alt="" />
          <div style="margin: 5px">Lab Appointment System</div>
        </div>
        <div style="display: flex; align-items: center">
          <el-dropdown>
            <div style="cursor: pointer">
              <img :src="userInfo?.avatar" alt="" style="width: 30px; border-radius: 50%" />
              <div style="margin-left: 3px">{{ userInfo.name }}</div>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="goPerson">User Info</el-dropdown-item>
                <el-dropdown-item @click="handlelogout">Log out</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-container>
        <el-aside width="220px">
          <el-menu router style="height: 100%" default-active="/home">
            <el-menu-item index="/manager/home">
              <el-icon><icon-menu /></el-icon>
              <span>Home</span>
            </el-menu-item>
            <el-menu-item index="/manager/lab">
              <el-icon><House /></el-icon>
              <span>Lab Management</span>
            </el-menu-item>
            <el-menu-item index="/manager/equ">
              <el-icon><Setting /></el-icon>
              <span>Equipment Management</span>
            </el-menu-item>
            <el-menu-item index="/manager/user">
              <el-icon><User /></el-icon>
              <span>User Management</span>
            </el-menu-item>
          </el-menu>
        </el-aside>
        <el-main>
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import router from '@/router'
import { logout } from '@/utils/auth'
import { useUser } from '@/utils/user'
import { Document, Menu as IconMenu, Location, Setting, User } from '@element-plus/icons-vue'

const { userInfo } = useUser()
const handlelogout = () => {
  logout()
  router.push('/login')
}

const goPerson = () => {
  router.push('/manager/profile')
}
</script>
