import React, { useEffect } from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from './hooks/useRedux'
import { fetchCurrentUser, setInitialized } from './store/slices/authSlice'
import { fetchCategories } from './store/slices/questionsSlice'
import { fetchRoadSignSeries } from './store/slices/roadSignsSlice'
import { onOnlineStatusChange, isPWAInstalled } from './utils/pwa'
import { setOffline, setInstallPrompt, openModal } from './store/slices/uiSlice'

import Header from './components/Header'
import Navigation from './components/Navigation'
import Footer from './components/Footer'
import AuthModal from './components/AuthModal'

import Home from './pages/Home'
import Practice from './pages/Practice'
import Exam from './pages/Exam'
import Quiz from './pages/Quiz'
import Results from './pages/Results'
import Progress from './pages/Progress'
import RoadSigns from './pages/RoadSigns'

// Protected route wrapper. Waits for the initial auth hydration to finish
// (`initialized`) before deciding whether to redirect, so that a valid session
// is not bounced to Home while `fetchCurrentUser()` is still in flight.
const ProtectedRoute = ({ children }) => {
  const dispatch = useAppDispatch()
  const { isAuthenticated, initialized } = useAppSelector((state) => state.auth)

  useEffect(() => {
    if (initialized && !isAuthenticated) {
      dispatch(openModal('login'))
    }
  }, [initialized, isAuthenticated, dispatch])

  if (!initialized) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-secondary-50">
        <div className="text-center">
          <svg className="animate-spin h-12 w-12 text-primary-600 mx-auto mb-4" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
          </svg>
          <p className="text-secondary-600">Loading...</p>
        </div>
      </div>
    )
  }

  if (!isAuthenticated) {
    return <Navigate to="/" replace />
  }

  return children
}

function App() {
  const dispatch = useAppDispatch()
  const { token } = useAppSelector((state) => state.auth)
  const { modals, showInstallPrompt } = useAppSelector((state) => state.ui)

  // Initialize app
  useEffect(() => {
    // Check if user is already logged in
    if (token) {
      dispatch(fetchCurrentUser())
    } else {
      // No token to validate — auth hydration is already complete.
      dispatch(setInitialized())
    }
    
    // Load initial data
    dispatch(fetchCategories())
    dispatch(fetchRoadSignSeries())

    // Handle online/offline
    const cleanupOnline = onOnlineStatusChange((online) => {
      dispatch(setOffline(!online))
    })

    // Handle PWA install prompt
    const handleBeforeInstallPrompt = (e) => {
      e.preventDefault()
      dispatch(setInstallPrompt(e))
    }

    const handleAppInstalled = () => {
      dispatch(setInstallPrompt(null))
    }

    window.addEventListener('beforeinstallprompt', handleBeforeInstallPrompt)
    window.addEventListener('appinstalled', handleAppInstalled)

    return () => {
      cleanupOnline()
      window.removeEventListener('beforeinstallprompt', handleBeforeInstallPrompt)
      window.removeEventListener('appinstalled', handleAppInstalled)
    }
  }, [dispatch, token])

  return (
    <div className="App min-h-screen flex flex-col">
      <Header />
      <Navigation />
      
      <main className="flex-1">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/practice" element={<Practice />} />
          <Route path="/exam" element={<Exam />} />
          <Route 
            path="/quiz/*" 
            element={
              <ProtectedRoute>
                <Quiz />
              </ProtectedRoute>
            } 
          />
          <Route 
            path="/results" 
            element={
              <ProtectedRoute>
                <Results />
              </ProtectedRoute>
            } 
          />
          <Route 
            path="/progress" 
            element={
              <ProtectedRoute>
                <Progress />
              </ProtectedRoute>
            } 
          />
          <Route path="/road-signs" element={<RoadSigns />} />
          <Route path="/login" element={<Navigate to="/" replace />} />
          <Route path="/register" element={<Navigate to="/" replace />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>

      <Footer />

      {/* Modals */}
      {modals.login && (
        <AuthModal 
          mode="login" 
          onSwitchMode={() => dispatch({ type: 'ui/openModal', payload: 'register' })}
        />
      )}
      {modals.register && (
        <AuthModal 
          mode="register" 
          onSwitchMode={() => dispatch({ type: 'ui/openModal', payload: 'login' })}
        />
      )}

      {/* PWA Install Prompt */}
      {showInstallPrompt && !isPWAInstalled() && (
        <div className="pwa-install-prompt">
          <div className="flex items-start gap-3">
            <div className="w-10 h-10 rounded-xl bg-primary-100 text-primary-600 flex items-center justify-center flex-shrink-0">
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 18h.01M8 21h8a2 2 0 002-2V5a2 2 0 00-2-2H8a2 2 0 00-2 2v14a2 2 0 002 2z" />
              </svg>
            </div>
            <div className="flex-1">
              <h4 className="font-medium text-secondary-900">Install App</h4>
              <p className="text-sm text-secondary-600 mt-1">
                Add Icelandic Driving Test to your home screen for offline access and a better experience.
              </p>
            </div>
            <div className="flex gap-2 mt-2">
              <button
                onClick={async () => {
                  const prompt = showInstallPrompt
                  if (prompt) {
                    await prompt.prompt()
                    await prompt.userChoice
                    dispatch(setInstallPrompt(null))
                  }
                }}
                className="btn-primary text-sm px-3 py-1.5"
              >
                Install
              </button>
              <button
                onClick={() => dispatch(setInstallPrompt(null))}
                className="btn-ghost text-sm px-3 py-1.5"
              >
                Later
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Offline Indicator */}
      <div className={`offline-indicator ${!navigator.onLine ? '' : 'hidden'}`} />
    </div>
  )
}

export default App