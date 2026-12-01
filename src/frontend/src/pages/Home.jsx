import React from 'react'
import { Link } from 'react-router-dom'

const Home = () => {
  const features = [
    {
      icon: 'book-open',
      title: 'Practice Mode',
      description: 'Answer random questions by category with instant feedback and detailed explanations for every answer.',
      href: '/practice',
      color: 'primary',
    },
    {
      icon: 'clock',
      title: 'Mock Exam',
      description: 'Take a full timed exam simulation with 50 questions. Get pass/fail results and review your answers.',
      href: '/exam',
      color: 'warning',
    },
    {
      icon: 'bar-chart-2',
      title: 'Progress Dashboard',
      description: 'Track your performance per category, identify weak areas, and maintain your learning streak.',
      href: '/progress',
      color: 'success',
    },
    {
      icon: 'signpost',
      title: 'Road Sign Reference',
      description: 'Browse all Icelandic road signs organized by series. Search by code, name, or description.',
      href: '/road-signs',
      color: 'secondary',
    },
  ]

  const icons = {
    'book-open': (
      <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
      </svg>
    ),
    clock: (
      <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
    ),
    'bar-chart-2': (
      <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
      </svg>
    ),
    signpost: (
      <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
      </svg>
    ),
  }

  const colorClasses = {
    primary: 'bg-primary-100 text-primary-600',
    warning: 'bg-warning-50 text-warning-600',
    success: 'bg-success-50 text-success-600',
    secondary: 'bg-secondary-100 text-secondary-600',
  }

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative bg-gradient-to-b from-primary-50 via-white to-white py-20 lg:py-32">
        <div className="container-main">
          <div className="max-w-3xl mx-auto text-center">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary-100 text-primary-700 text-sm font-medium mb-6">
              <span className="relative flex h-2 w-2">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-primary-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2 w-2 bg-primary-500"></span>
              </span>
              Works offline • Installable PWA • Free forever
            </div>
            <h1 className="text-4xl lg:text-6xl font-bold text-secondary-900 tracking-tight mb-6 text-balance">
              Ace Your Icelandic{' '}
              <span className="text-primary-600">Driving Theory Test</span>
            </h1>
            <p className="text-lg lg:text-xl text-secondary-600 mb-10 max-w-2xl mx-auto">
              Practice with real exam questions, take timed mock tests, track your progress, and master every road sign. Built for Iceland's driving theory test.
            </p>
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
              <Link to="/practice" className="btn-primary text-lg px-8 py-3">
                Start Practicing Free
              </Link>
              <Link to="/exam" className="btn-outline text-lg px-8 py-3">
                Try Mock Exam
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 lg:py-28 bg-white">
        <div className="container-main">
          <div className="text-center max-w-2xl mx-auto mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-4">
              Everything You Need to Pass
            </h2>
            <p className="text-secondary-600 text-lg">
              Four powerful tools designed to help you master the Icelandic driving theory test at your own pace.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {features.map((feature) => (
              <Link
                key={feature.href}
                to={feature.href}
                className="card-hover p-6 h-full flex flex-col"
              >
                <div className={`w-12 h-12 rounded-xl flex items-center justify-center ${colorClasses[feature.color]} mb-4`}>
                  {icons[feature.icon]}
                </div>
                <h3 className="text-xl font-semibold text-secondary-900 mb-2">{feature.title}</h3>
                <p className="text-secondary-600 flex-1 mb-4">{feature.description}</p>
                <span className="font-medium text-primary-600 hover:text-primary-700 flex items-center gap-1">
                  Get started
                  <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 8l4 4m0 0l-4 4m4-4H3" />
                  </svg>
                </span>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="py-20 lg:py-28 bg-secondary-50">
        <div className="container-main">
          <div className="text-center max-w-2xl mx-auto mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-4">
              How It Works
            </h2>
            <p className="text-secondary-600 text-lg">
              Simple steps to prepare for your driving theory test.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
              {
                step: '01',
                title: 'Choose Your Mode',
                description: 'Pick practice mode for targeted learning or mock exam for full test simulation.',
              },
              {
                step: '02',
                title: 'Answer Questions',
                description: 'Get instant feedback with explanations. Learn from every mistake.',
              },
              {
                step: '03',
                title: 'Track Progress',
                description: 'Monitor your improvement with detailed stats, weak area identification, and streaks.',
              },
            ].map((item) => (
              <div key={item.step} className="text-center">
                <div className="w-16 h-16 rounded-2xl bg-primary-100 text-primary-600 flex items-center justify-center mx-auto mb-6 text-2xl font-bold">
                  {item.step}
                </div>
                <h3 className="text-xl font-semibold text-secondary-900 mb-2">{item.title}</h3>
                <p className="text-secondary-600">{item.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 lg:py-28 bg-secondary-900">
        <div className="container-main text-center">
          <h2 className="text-3xl lg:text-4xl font-bold text-white mb-4">
            Ready to Pass Your Test?
          </h2>
          <p className="text-secondary-300 text-lg mb-8 max-w-2xl mx-auto">
            Join thousands of learners who have successfully prepared for their Icelandic driving theory test. Start practicing today — completely free.
          </p>
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
            <Link to="/practice" className="btn-success text-lg px-8 py-3 bg-success-500 hover:bg-success-600">
              Start Free Practice
            </Link>
            <Link to="/road-signs" className="btn-outline text-lg px-8 py-3 border-secondary-300 text-white hover:bg-secondary-800">
              Browse Road Signs
            </Link>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Home