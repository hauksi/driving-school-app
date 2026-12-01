import React, { useEffect } from 'react'
import { Link } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { fetchOverallProgress, fetchUserAttempts } from '../store/slices/progressSlice'
import { fetchCategories } from '../store/slices/questionsSlice'
import { formatDateTime, getCategoryColor } from '../utils/helpers'

const Progress = () => {
  const dispatch = useAppDispatch()
  const { overall, attempts, isLoading } = useAppSelector((state) => state.progress)
  const { categories: allCategories } = useAppSelector((state) => state.questions)
  const { isAuthenticated } = useAppSelector((state) => state.auth)

  useEffect(() => {
    dispatch(fetchCategories())
    dispatch(fetchOverallProgress())
    dispatch(fetchUserAttempts({ limit: 20 }))
  }, [dispatch])

  if (!isAuthenticated) {
    return (
      <div className="min-h-screen bg-secondary-50 flex items-center justify-center">
        <div className="container-main text-center py-12">
          <svg className="w-16 h-16 text-secondary-300 mx-auto mb-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
          </svg>
          <h1 className="text-2xl font-bold text-secondary-900 mb-2">Login Required</h1>
          <p className="text-secondary-600 mb-6">Please log in to view your progress dashboard and track your learning journey.</p>
          <div className="flex flex-col sm:flex-row gap-3 justify-center">
            <Link to="/login" className="btn-primary">Login</Link>
            <Link to="/register" className="btn-outline">Create Account</Link>
          </div>
        </div>
      </div>
    )
  }

  if (isLoading && !overall) {
    return (
      <div className="min-h-screen bg-secondary-50 flex items-center justify-center">
        <div className="text-center">
          <svg className="animate-spin h-12 w-12 text-primary-600 mx-auto mb-4" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
          </svg>
          <p className="text-secondary-600">Loading your progress...</p>
        </div>
      </div>
    )
  }

  const categoryProgress = overall?.categories || []
  const weakCategories = categoryProgress
    .filter(c => c.questions_answered > 5)
    .sort((a, b) => {
      const aAcc = a.questions_answered > 0 ? a.questions_correct / a.questions_answered : 0
      const bAcc = b.questions_answered > 0 ? b.questions_correct / b.questions_answered : 0
      return aAcc - bAcc
    })
    .slice(0, 3)

  const strongCategories = categoryProgress
    .filter(c => c.questions_answered > 5)
    .sort((a, b) => {
      const aAcc = a.questions_answered > 0 ? a.questions_correct / a.questions_answered : 0
      const bAcc = b.questions_answered > 0 ? b.questions_correct / b.questions_answered : 0
      return bAcc - aAcc
    })
    .slice(0, 3)

  return (
    <div className="min-h-screen bg-secondary-50">
      <div className="container-main py-8 lg:py-12">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-2">Progress Dashboard</h1>
          <p className="text-secondary-600 text-lg">Track your learning journey and identify areas for improvement</p>
        </div>

        {/* Overall Stats Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="stat-card">
            <div className="flex items-center justify-between">
              <div>
                <div className="stat-value">{overall?.total_questions_answered || 0}</div>
                <div className="stat-label">Questions Answered</div>
              </div>
              <div className="w-12 h-12 rounded-xl bg-primary-100 text-primary-600 flex items-center justify-center">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
            </div>
          </div>

          <div className="stat-card">
            <div className="flex items-center justify-between">
              <div>
                <div className="stat-value text-success-600">{overall?.total_questions_correct || 0}</div>
                <div className="stat-label">Correct Answers</div>
              </div>
              <div className="w-12 h-12 rounded-xl bg-success-50 text-success-600 flex items-center justify-center">
                <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
              </div>
            </div>
          </div>

          <div className="stat-card">
            <div className="flex items-center justify-between">
              <div>
                <div className="stat-value text-primary-600">{overall?.overall_accuracy || 0}%</div>
                <div className="stat-label">Overall Accuracy</div>
              </div>
              <div className="w-12 h-12 rounded-xl bg-primary-100 text-primary-600 flex items-center justify-center">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
              </div>
            </div>
          </div>

          <div className="stat-card">
            <div className="flex items-center justify-between">
              <div>
                <div className="stat-value text-warning-600">{overall?.current_streak || 0}</div>
                <div className="stat-label">Current Streak</div>
              </div>
              <div className="w-12 h-12 rounded-xl bg-warning-50 text-warning-600 flex items-center justify-center">
                <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                </svg>
              </div>
            </div>
          </div>
        </div>

        {/* Streak Info */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
          {/* Best Streak */}
          <div className="card p-6 lg:col-span-1">
            <div className="flex items-center gap-4">
              <div className="w-14 h-14 rounded-xl bg-warning-100 text-warning-600 flex items-center justify-center">
                <svg className="w-7 h-7" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                </svg>
              </div>
              <div>
                <p className="text-sm text-secondary-500">Best Streak</p>
                <p className="text-2xl font-bold text-secondary-900">{overall?.best_streak || 0}</p>
                <p className="text-xs text-secondary-500">Longest consecutive correct answers</p>
              </div>
            </div>
          </div>

          {/* Weak Areas */}
          <div className="card p-6 lg:col-span-2">
            <h3 className="font-semibold text-secondary-900 mb-4 flex items-center gap-2">
              <svg className="w-5 h-5 text-danger-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
              Areas Needing Attention
            </h3>
            {weakCategories.length > 0 ? (
              <div className="space-y-3">
                {weakCategories.map((cat) => {
                  const category = allCategories.find(c => c.id === cat.category_id)
                  const accuracy = cat.questions_answered > 0 
                    ? Math.round((cat.questions_correct / cat.questions_answered) * 100) 
                    : 0
                  return (
                    <Link
                      key={cat.category_id}
                      to={`/practice?category=${cat.category_id}`}
                      className="category-progress-item hover:bg-danger-50"
                    >
                      <div className="category-progress-info">
                        <p className="category-progress-name">{category?.name_icelandic || 'Unknown'}</p>
                        <p className="category-progress-stats">
                          {cat.questions_correct} / {cat.questions_answered} correct • {accuracy}% accuracy
                        </p>
                      </div>
                      <div className="category-progress-bar">
                        <div 
                          className="progress-bar-fill bg-danger-500" 
                          style={{ width: `${accuracy}%` }}
                        />
                      </div>
                      <span className="badge badge-danger ml-3">Practice</span>
                    </Link>
                  )
                })}
              </div>
            ) : (
              <p className="text-secondary-500 text-center py-4">
                No weak areas identified yet. Complete more questions to see insights.
              </p>
            )}
          </div>
        </div>

        {/* Category Progress */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          {/* All Categories */}
          <div className="card">
            <div className="p-4 border-b border-secondary-200">
              <h3 className="font-semibold text-secondary-900">All Categories</h3>
            </div>
            <div className="divide-y divide-secondary-200">
              {allCategories.map((category) => {
                const progress = categoryProgress.find(p => p.category_id === category.id)
                const answered = progress?.questions_answered || 0
                const correct = progress?.questions_correct || 0
                const accuracy = answered > 0 ? Math.round((correct / answered) * 100) : 0
                const color = getCategoryColor(accuracy)

                return (
                  <Link
                    key={category.id}
                    to={`/practice?category=${category.id}`}
                    className="category-progress-item hover:bg-secondary-50"
                  >
                    <div className="category-progress-info">
                      <p className="category-progress-name">{category.name_icelandic}</p>
                      <p className="category-progress-stats">
                        {category.name} • {answered} answered • {correct} correct
                      </p>
                    </div>
                    <div className="category-progress-bar">
                      <div 
                        className={`progress-bar-fill ${color === 'success' ? 'bg-success-500' : color === 'warning' ? 'bg-warning-500' : 'bg-danger-500'}`} 
                        style={{ width: `${accuracy}%` }}
                      />
                    </div>
                    <span className={`badge ml-3 ${color === 'success' ? 'badge-success' : color === 'warning' ? 'badge-warning' : 'badge-danger'}`}>
                      {accuracy}% {answered > 0 ? 'accuracy' : 'not started'}
                    </span>
                  </Link>
                )
              })}
            </div>
          </div>

          {/* Strong Areas */}
          <div className="card">
            <div className="p-4 border-b border-secondary-200">
              <h3 className="font-semibold text-secondary-900 flex items-center gap-2">
                <svg className="w-5 h-5 text-success-500" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
                Strong Areas
              </h3>
            </div>
            <div className="divide-y divide-secondary-200">
              {strongCategories.length > 0 ? (
                strongCategories.map((cat) => {
                  const category = allCategories.find(c => c.id === cat.category_id)
                  const accuracy = cat.questions_answered > 0 
                    ? Math.round((cat.questions_correct / cat.questions_answered) * 100) 
                    : 0
                  return (
                    <div key={cat.category_id} className="p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="font-medium text-secondary-900">{category?.name_icelandic || 'Unknown'}</p>
                          <p className="text-sm text-secondary-500">
                            {cat.questions_correct} / {cat.questions_answered} correct • {accuracy}% accuracy
                          </p>
                        </div>
                        <span className="badge badge-success">{accuracy}%</span>
                      </div>
                    </div>
                  )
                })
              ) : (
                <p className="text-center text-secondary-500 py-8">Complete more questions to see your strengths</p>
              )}
            </div>
          </div>
        </div>

        {/* Recent Activity */}
        <div className="card">
          <div className="p-4 border-b border-secondary-200 flex items-center justify-between">
            <h3 className="font-semibold text-secondary-900">Recent Activity</h3>
            <Link to="/progress/history" className="text-sm text-primary-600 hover:text-primary-700">View All</Link>
          </div>
          <div className="divide-y divide-secondary-200">
            {attempts.slice(0, 10).length > 0 ? (
              attempts.slice(0, 10).map((attempt) => (
                <div key={attempt.id} className="p-4 flex items-center justify-between">
                  <div className="flex items-center gap-4">
                    <div className={`w-10 h-10 rounded-full flex items-center justify-center ${attempt.is_correct ? 'bg-success-100 text-success-600' : 'bg-danger-100 text-danger-600'}`}>
                      {attempt.is_correct ? (
                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                        </svg>
                      ) : (
                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                        </svg>
                      )}
                    </div>
                    <div>
                      <p className="font-medium text-secondary-900">
                        {attempt.question?.category || 'Question'}
                      </p>
                      <p className="text-sm text-secondary-500">
                        {attempt.question?.question?.substring(0, 60)}...
                      </p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="text-sm text-secondary-500">{formatDateTime(attempt.timestamp)}</p>
                    <span className={`badge ${attempt.is_correct ? 'badge-success' : 'badge-danger'}`}>
                      {attempt.is_correct ? 'Correct' : 'Incorrect'}
                    </span>
                  </div>
                </div>
              ))
            ) : (
              <div className="p-8 text-center">
                <svg className="w-12 h-12 text-secondary-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
                </svg>
                <p className="text-secondary-500">No activity yet. Start practicing to see your progress!</p>
              </div>
            )}
          </div>
        </div>

        {/* Quick Actions */}
        <div className="mt-8 grid grid-cols-1 sm:grid-cols-3 gap-4">
          <Link to="/practice" className="card-hover p-6 text-center">
            <div className="w-12 h-12 rounded-xl bg-primary-100 text-primary-600 flex items-center justify-center mx-auto mb-4">
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
              </svg>
            </div>
            <h3 className="font-semibold text-secondary-900 mb-1">Practice Mode</h3>
            <p className="text-sm text-secondary-500">Target specific categories</p>
          </Link>
          <Link to="/exam" className="card-hover p-6 text-center">
            <div className="w-12 h-12 rounded-xl bg-warning-50 text-warning-600 flex items-center justify-center mx-auto mb-4">
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <h3 className="font-semibold text-secondary-900 mb-1">Mock Exam</h3>
            <p className="text-sm text-secondary-500">Full timed test simulation</p>
          </Link>
          <Link to="/road-signs" className="card-hover p-6 text-center">
            <div className="w-12 h-12 rounded-xl bg-success-50 text-success-600 flex items-center justify-center mx-auto mb-4">
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <h3 className="font-semibold text-secondary-900 mb-1">Road Signs</h3>
            <p className="text-sm text-secondary-500">Browse all signs</p>
          </Link>
        </div>
      </div>
    </div>
  )
}

export default Progress