import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { closeSidebar } from '../store/slices/uiSlice'

const Navigation = () => {
  const location = useLocation()
  const dispatch = useAppDispatch()
  const { isSidebarOpen } = useAppSelector((state) => state.ui)

  const navItems = [
    { path: '/', label: 'Forsíða', icon: 'home' },
    { path: '/practice', label: 'Æfingar', icon: 'book-open', description: 'Handahófskenndar spurningar með skýringum strax' },
    { path: '/exam', label: 'Prófæfing', icon: 'clock', description: 'Tímasett eftirlíking af prófinu' },
    { path: '/progress', label: 'Framvinda', icon: 'bar-chart-2', description: 'Tölfræði, veikir blettir og samfelldir dagar' },
    { path: '/road-signs', label: 'Umferðarmerki', icon: 'signpost', description: 'Skoða og leita í öllum umferðarmerkjum' },
  ]

  const icons = {
    home: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" />
      </svg>
    ),
    'book-open': (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
      </svg>
    ),
    clock: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
    ),
    'bar-chart-2': (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
      </svg>
    ),
    signpost: (
      <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
      </svg>
    ),
  }

  if (!isSidebarOpen) return null

  return (
    <>
      <div
        className="fixed inset-0 bg-black/50 z-40 lg:hidden"
        onClick={() => dispatch(closeSidebar())}
        aria-hidden="true"
      />
      <aside className="fixed top-0 left-0 h-full w-72 bg-white border-r border-secondary-200 z-50 lg:hidden animate-slide-up">
        <div className="flex flex-col h-full">
          {/* Header */}
          <div className="p-4 border-b border-secondary-200">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-semibold text-secondary-900">Valmynd</h2>
              <button
                onClick={() => dispatch(closeSidebar())}
                className="p-2 rounded-lg hover:bg-secondary-100"
                aria-label="Loka valmynd"
              >
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>
          </div>

          {/* Navigation items */}
          <nav className="flex-1 p-4 overflow-y-auto">
            <ul className="space-y-1" role="navigation" aria-label="Aðalvalmynd">
              {navItems.map((item) => {
                const isActive = location.pathname === item.path
                return (
                  <li key={item.path}>
                    <Link
                      to={item.path}
                      onClick={() => dispatch(closeSidebar())}
                      className={`flex items-start gap-3 p-3 rounded-xl transition-colors ${
                        isActive
                          ? 'bg-primary-50 text-primary-700'
                          : 'text-secondary-600 hover:bg-secondary-50 hover:text-secondary-900'
                      }`}
                    >
                      <span className="flex-shrink-0 mt-0.5" aria-hidden="true">
                        {icons[item.icon]}
                      </span>
                      <div className="flex-1 min-w-0">
                        <span className="font-medium block truncate">{item.label}</span>
                        <span className="text-xs text-secondary-500 mt-0.5 block">{item.description}</span>
                      </div>
                      {isActive && (
                        <svg className="w-5 h-5 flex-shrink-0 text-primary-500" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                        </svg>
                      )}
                    </Link>
                  </li>
                )
              })}
            </ul>
          </nav>

          {/* Footer */}
          <div className="p-4 border-t border-secondary-200">
            <p className="text-xs text-secondary-500 text-center">
              Ökupróf – útgáfa 1.0.0
            </p>
          </div>
        </div>
      </aside>
    </>
  )
}

export default Navigation