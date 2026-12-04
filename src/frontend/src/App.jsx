import React, { useEffect } from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from './hooks/useRedux'
import { fetchCategories } from './store/slices/questionsSlice'
import { fetchRoadSignSeries } from './store/slices/roadSignsSlice'
import { onOnlineStatusChange, isPWAInstalled } from './utils/pwa'
import { setOffline, setInstallPrompt } from './store/slices/uiSlice'

import Header from './components/Header'
import Navigation from './components/Navigation'
import Footer from './components/Footer'

import Home from './pages/Home'
import Practice from './pages/Practice'
import Exam from './pages/Exam'
import Quiz from './pages/Quiz'
import Results from './pages/Results'
import Progress from './pages/Progress'
import RoadSigns from './pages/RoadSigns'

function App() {
  const dispatch = useAppDispatch()
  const { showInstallPrompt } = useAppSelector((state) => state.ui)

  // Initialize app
  useEffect(() => {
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
  }, [dispatch])

  return (
    <div className="App min-h-screen flex flex-col">
      <Header />
      <Navigation />
      
      <main className="flex-1">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/practice" element={<Practice />} />
          <Route path="/exam" element={<Exam />} />
          <Route path="/quiz/*" element={<Quiz />} />
          <Route path="/results" element={<Results />} />
          <Route path="/progress" element={<Progress />} />
          <Route path="/road-signs" element={<RoadSigns />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>

      <Footer />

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
              <h4 className="font-medium text-secondary-900">Setja upp appið</h4>
              <p className="text-sm text-secondary-600 mt-1">
                Settu Ökupróf á heimaskjáinn til að geta æft án nettengingar.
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
                Setja upp
              </button>
              <button
                onClick={() => dispatch(setInstallPrompt(null))}
                className="btn-ghost text-sm px-3 py-1.5"
              >
                Seinna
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