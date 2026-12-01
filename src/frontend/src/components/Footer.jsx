import React from 'react'
import { Link } from 'react-router-dom'

const currentYear = new Date().getFullYear()

const Footer = () => {

  const footerLinks = {
    product: [
      { label: 'Practice Mode', href: '/practice' },
      { label: 'Mock Exam', href: '/exam' },
      { label: 'Progress Dashboard', href: '/progress' },
      { label: 'Road Signs', href: '/road-signs' },
    ],
    resources: [
      { label: 'Icelandic Traffic Rules', href: 'https://www.vegagerdin.is/english/' },
      { label: 'Road Sign Guide', href: 'https://www.vegagerdin.is/english/road-signs/' },
      { label: 'Practice Tests', href: '/practice' },
    ],
    legal: [
      { label: 'Privacy Policy', href: '/privacy' },
      { label: 'Terms of Service', href: '/terms' },
      { label: 'Cookie Policy', href: '/cookies' },
    ],
  }

  return (
    <footer className="bg-white border-t border-secondary-200 mt-auto">
      <div className="container-main py-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* Brand */}
          <div>
            <Link to="/" className="flex items-center gap-2 mb-4" aria-label="Home">
              <svg className="w-8 h-8 text-primary-600" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm-1-13h2v6h-2zm0 8h2v2h-2z" />
              </svg>
              <span className="text-xl font-bold text-secondary-900">Icelandic Driving Test</span>
            </Link>
            <p className="text-secondary-600 text-sm max-w-xs">
              Practice for your Icelandic driving theory test with realistic questions, timed mock exams, and a comprehensive road sign reference.
            </p>
          </div>

          {/* Product links */}
          <div>
            <h3 className="font-semibold text-secondary-900 mb-4">Product</h3>
            <ul className="space-y-2">
              {footerLinks.product.map((link) => (
                <li key={link.href}>
                  <Link
                    to={link.href}
                    className="text-secondary-600 hover:text-primary-600 text-sm transition-colors"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources */}
          <div>
            <h3 className="font-semibold text-secondary-900 mb-4">Resources</h3>
            <ul className="space-y-2">
              {footerLinks.resources.map((link) => (
                <li key={link.href}>
                  <a
                    href={link.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-secondary-600 hover:text-primary-600 text-sm transition-colors flex items-center gap-1"
                  >
                    {link.label}
                    <svg className="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                    </svg>
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </div>

        <div className="mt-8 pt-8 border-t border-secondary-200">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <p className="text-secondary-500 text-sm">
              © {currentYear} Icelandic Driving Theory Test. All rights reserved.
            </p>
            <div className="flex items-center gap-6">
              {footerLinks.legal.map((link) => (
                <Link
                  key={link.href}
                  to={link.href}
                  className="text-secondary-500 hover:text-primary-600 text-sm transition-colors"
                >
                  {link.label}
                </Link>
              ))}
            </div>
          </div>
        </div>
      </div>
    </footer>
  )
}

export default Footer