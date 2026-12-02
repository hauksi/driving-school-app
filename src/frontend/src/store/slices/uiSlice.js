import { createSlice } from '@reduxjs/toolkit'

const initialState = {
  isSidebarOpen: false,
  isOffline: false,
  theme: 'light',
  language: 'is',
  installPrompt: null,
  showInstallPrompt: false,
  notifications: [],
  modals: {
    login: false,
    register: false,
    sessionComplete: false,
    questionReview: false,
  },
}

const uiSlice = createSlice({
  name: 'ui',
  initialState,
  reducers: {
    toggleSidebar: (state) => {
      state.isSidebarOpen = !state.isSidebarOpen
    },
    closeSidebar: (state) => {
      state.isSidebarOpen = false
    },
    setOffline: (state, action) => {
      state.isOffline = action.payload
    },
    setTheme: (state, action) => {
      state.theme = action.payload
      localStorage.setItem('theme', action.payload)
      document.documentElement.classList.toggle('dark', action.payload === 'dark')
    },
    setLanguage: (state, action) => {
      state.language = action.payload
      localStorage.setItem('language', action.payload)
    },
    setInstallPrompt: (state, action) => {
      state.installPrompt = action.payload
      state.showInstallPrompt = !!action.payload
    },
    dismissInstallPrompt: (state) => {
      state.showInstallPrompt = false
    },
    addNotification: (state, action) => {
      state.notifications.push({
        id: Date.now(),
        ...action.payload,
      })
    },
    removeNotification: (state, action) => {
      state.notifications = state.notifications.filter((n) => n.id !== action.payload)
    },
    openModal: (state, action) => {
      // Only one auth modal at a time: switching login <-> register used to
      // stack both dialogs on top of each other.
      if (action.payload === 'login' || action.payload === 'register') {
        state.modals.login = false
        state.modals.register = false
      }
      state.modals[action.payload] = true
    },
    closeModal: (state, action) => {
      state.modals[action.payload] = false
    },
    closeAllModals: (state) => {
      Object.keys(state.modals).forEach((key) => {
        state.modals[key] = false
      })
    },
  },
})

export const {
  toggleSidebar,
  closeSidebar,
  setOffline,
  setTheme,
  setLanguage,
  setInstallPrompt,
  dismissInstallPrompt,
  addNotification,
  removeNotification,
  openModal,
  closeModal,
  closeAllModals,
} = uiSlice.actions
export default uiSlice.reducer