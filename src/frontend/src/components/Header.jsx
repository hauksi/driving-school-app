import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'

const Header = () => {
  const location = useLocation()
  const dispatch = useAppDispatch()
  const { isSidebarOpen } = useAppSelector((state) => state.ui)

  const navLinks = [
    { path: '/', label: 'Forsíða', icon: 'home' },
    { path: '/practice', label: 'Æfingar', icon: 'book-open' },
    { path: '/exam', label: 'Prófæfing', icon: 'clock' },
    { path: '/progress', label: 'Framvinda', icon: 'bar-chart-2' },
    { path: '/road-signs', label: 'Umferðarmerki', icon: 'signpost' },
  ]

  return (
    <header className="bg-white border-b border-secondary-200 sticky top-0 z-40">
      <div className="container-main">
        <div className="flex items-center justify-between h-16">
          {/* Logo and mobile menu */}
          <div className="flex items-center gap-4">
            <button
              className="lg:hidden p-2 rounded-lg hover:bg-secondary-100"
              onClick={() => dispatch({ type: 'ui/toggleSidebar' })}
              aria-label="Opna/loka valmynd"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                {isSidebarOpen ? (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                ) : (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
                )}
              </svg>
            </button>

            <Link to="/" className="flex items-center gap-2" aria-label="Forsíða">
              <svg className="w-8 h-8 text-primary-600" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm-1-13h2v6h-2zm0 8h2v2h-2z" />
              </svg>
              <span className="text-xl font-bold text-secondary-900 hidden sm:block">
                Ökupróf
              </span>
            </Link>
          </div>

          {/* Desktop navigation */}
          <nav className="hidden lg:flex items-center gap-1">
            {navLinks.map((link) => (
              <Link
                key={link.path}
                to={link.path}
                className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                  location.pathname === link.path
                    ? 'bg-primary-50 text-primary-700'
                    : 'text-secondary-600 hover:bg-secondary-100 hover:text-secondary-900'
                }`}
              >
                {link.label}
              </Link>
            ))}
          </nav>

        </div>
      </div>
    </header>
  )
}

export default Header