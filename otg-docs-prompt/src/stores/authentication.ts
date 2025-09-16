import router from '@/router'
import { defineStore } from 'pinia'
import { CONFIG } from '@/config'

export const useAuthenticationStore = defineStore('authenticationStore', {
  state: () => ({
    profile: {} as Record<string, any>
  }),
  actions: {
    async login(body: { username: string; password: string; remember: boolean }) {
      try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/auth/login`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(body),
        })

        const data = await response.json()
        console.log("Login API response:", data)

        if (response.ok && data.access_token) {
          // ✅ store token and username
          localStorage.setItem('username', body.username)
          localStorage.setItem('token', data.access_token)

          // redirect to home
          router.push({ path: '/' }).catch((err) => console.error(err))
        } else {
          console.error('Login failed:', data.message)
        }
      } catch (error) {
        console.error('Failed to fetch authentications:', error)
      }
    },

    async logout() {
      try {
        const token = localStorage.getItem('token')
        await fetch(`${CONFIG.API_BASE_URL}/auth/logout`, {
          method: 'POST',
          headers: {
            Authorization: 'Bearer ' + token,
          },
        })
      } catch (error) {
        console.error('Logout error:', error)
      } finally {
        // ✅ always clear client-side token
        localStorage.removeItem('username')
        localStorage.removeItem('token')
        router.push({ path: '/login' }).catch((err) => console.error(err))
      }
    },

    async getProfile() {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`${CONFIG.API_BASE_URL}/auth/profile`, {
          headers: { Authorization: 'Bearer ' + token },
        })

        if (response.status === 401) {
          localStorage.removeItem('token')
          router.push({ path: '/login' }).catch((err) => console.error(err))
          return
        }

        const profileData = await response.json()
        this.profile = profileData
        return profileData
      } catch (error) {
        console.error('Failed to fetch profile:', error)
      }
    },
  },
})
