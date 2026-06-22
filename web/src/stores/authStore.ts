import { create } from 'zustand'

interface User {
  id: number
  username: string
  email?: string
  full_name?: string
  role: string
  status: string
}

interface AuthStore {
  token: string | null
  user: User | null
  isLoggedIn: boolean
  login: (token: string, user: User) => void
  logout: () => void
  setToken: (token: string) => void
}

export const useAuthStore = create<AuthStore>((set) => ({
  token: localStorage.getItem('access_token'),
  user: JSON.parse(localStorage.getItem('user') || 'null'),
  isLoggedIn: !!localStorage.getItem('access_token'),

  login: (token, user) => {
    localStorage.setItem('access_token', token)
    localStorage.setItem('user', JSON.stringify(user))
    set({ token, user, isLoggedIn: true })
  },

  logout: () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user')
    set({ token: null, user: null, isLoggedIn: false })
  },

  setToken: (token) => {
    localStorage.setItem('access_token', token)
    set({ token })
  },
}))