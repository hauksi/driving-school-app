// Service worker registration for PWA
export const registerSW = async () => {
  if ('serviceWorker' in navigator) {
    try {
      const registration = await navigator.serviceWorker.register('/sw.js', {
        scope: '/',
      })

      console.log('SW registered:', registration.scope)

      // Check for updates
      registration.addEventListener('updatefound', () => {
        const newWorker = registration.installing
        newWorker.addEventListener('statechange', () => {
          if (newWorker.state === 'installed' && navigator.serviceWorker.controller) {
            // New content available
            dispatchUpdateAvailable()
          }
        })
      })

      // Reload when a new version takes over. On a first visit there is no
      // old version, and reloading would throw away what the visitor just did.
      const hadController = !!navigator.serviceWorker.controller
      let refreshing = false
      navigator.serviceWorker.addEventListener('controllerchange', () => {
        if (refreshing || !hadController) return
        refreshing = true
        window.location.reload()
      })

      return registration
    } catch (error) {
      console.error('SW registration failed:', error)
    }
  }
}

// Notify user of update
const dispatchUpdateAvailable = () => {
  const event = new CustomEvent('sw-update-available')
  window.dispatchEvent(event)
}

// Listen for update available
export const onSWUpdateAvailable = (callback) => {
  window.addEventListener('sw-update-available', callback)
  return () => window.removeEventListener('sw-update-available', callback)
}

// Install PWA
export const installPWA = async (deferredPrompt) => {
  if (!deferredPrompt) return false

  try {
    await deferredPrompt.prompt()
    const { outcome } = await deferredPrompt.userChoice
    return outcome === 'accepted'
  } catch (error) {
    console.error('PWA install failed:', error)
    return false
  }
}

// Check if app is installed
export const isPWAInstalled = () => {
  return window.matchMedia('(display-mode: standalone)').matches ||
         window.navigator.standalone === true
}

// Check if online
export const isOnline = () => navigator.onLine

// Listen for online/offline events
export const onOnlineStatusChange = (callback) => {
  const handler = () => callback(navigator.onLine)
  window.addEventListener('online', handler)
  window.addEventListener('offline', handler)
  return () => {
    window.removeEventListener('online', handler)
    window.removeEventListener('offline', handler)
  }
}

// Cache management
export const clearCache = async () => {
  if ('caches' in window) {
    const cacheNames = await caches.keys()
    await Promise.all(cacheNames.map((name) => caches.delete(name)))
  }
}

// Get cache size
export const getCacheSize = async () => {
  if ('caches' in window) {
    const cacheNames = await caches.keys()
    let totalSize = 0
    for (const name of cacheNames) {
      const cache = await caches.open(name)
      const requests = await cache.keys()
      for (const request of requests) {
        const response = await cache.match(request)
        if (response) {
          const blob = await response.blob()
          totalSize += blob.size
        }
      }
    }
    return totalSize
  }
  return 0
}

// Format bytes
export const formatBytes = (bytes, decimals = 2) => {
  if (bytes === 0) return '0 Bytes'
  const k = 1024
  const dm = decimals < 0 ? 0 : decimals
  const sizes = ['Bytes', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i]
}