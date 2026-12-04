import React, { useEffect, useState, useMemo } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { fetchOverallProgress } from '../store/slices/progressSlice'
import { formatDateTime } from '../utils/helpers'
import ProposedAnswer from '../components/ProposedAnswer'

const Results = () => {
  const navigate = useNavigate()
  const dispatch = useAppDispatch()
  
  const { session, answers } = useAppSelector((state) => state.testSession)
  const [showReview, setShowReview] = useState(false)
  const [reviewIndex, setReviewIndex] = useState(0)

  const completedAt = useMemo(() => 
    session?.completed_at ? new Date(session.completed_at) : new Date(), 
    [session?.completed_at]
  )

  useEffect(() => {
    if (!session) {
      navigate('/')
      return
    }
    dispatch(fetchOverallProgress())
  }, [session, dispatch, navigate])

  if (!session) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-secondary-50">
        <div className="text-center">
          <svg className="animate-spin h-12 w-12 text-primary-600 mx-auto mb-4" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
          </svg>
          <p className="text-secondary-600">Hleð niðurstöðum…</p>
        </div>
      </div>
    )
  }

  const sessionQuestions = session.questions || []
  // Answers are keyed by question id, so scoring does not depend on the order
  // questions were answered in.
  const correctAnswers = sessionQuestions.filter(
    (q) => answers[q.id] !== undefined && answers[q.id] === q.answer
  ).length

  const answeredCount = Object.keys(answers).length
  const incorrectAnswers = answeredCount - correctAnswers
  const percentage = sessionQuestions.length > 0 
    ? Math.round((correctAnswers / sessionQuestions.length) * 100) 
    : 0
  
  const passed = session.passed || percentage >= 90
  const isExamMode = session.mode === 'exam'

  const categoryStats = sessionQuestions.reduce((acc, q) => {
    const key = q.category || 'Almennt'
    if (!acc[key]) acc[key] = { total: 0, correct: 0 }
    acc[key].total++
    if (answers[q.id] !== undefined && answers[q.id] === q.answer) acc[key].correct++
    return acc
  }, {})
  
  const getQuestionResult = (index) => {
    const question = sessionQuestions[index]
    if (!question) return null
    const userAnswer = answers[question.id]
    return {
      question,
      userAnswer,
      correctAnswer: question.answer,
      isCorrect: userAnswer !== undefined && question.answer === userAnswer,
      explanation: question.explanation,
    }
  }

  return (
    <div className="min-h-screen bg-secondary-50">
      <div className="container-main py-8 lg:py-12">
        {/* Header */}
        <div className="mb-8 text-center">
          <h1 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-2">
            {isExamMode ? 'Niðurstöður prófs' : 'Æfingu lokið'}
          </h1>
          <p className="text-secondary-600">
            {isExamMode 
              ? `Lokið ${formatDateTime(completedAt)}`
              : `${sessionQuestions.length} spurningum svarað`
            }
          </p>
        </div>

        {/* Main Result Card */}
        <div className="max-w-2xl mx-auto mb-8">
          <div className={`card p-8 text-center ${passed ? 'border-success-200' : 'border-danger-200'}`}>
            <div className="mb-6">
              <div className={`inline-flex w-24 h-24 rounded-full mx-auto mb-4 ${passed ? 'bg-success-100' : 'bg-danger-100'}`}>
                {passed ? (
                  <svg className="w-12 h-12 text-success-600 mx-auto mt-2" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                  </svg>
                ) : (
                  <svg className="w-12 h-12 text-danger-600 mx-auto mt-2" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                  </svg>
                )}
              </div>
              <h2 className={`text-3xl font-bold ${passed ? 'text-success-700' : 'text-danger-700'}`}>
                {passed ? 'STAÐIÐ' : 'FALLIÐ'}
              </h2>
              {isExamMode && (
                <p className="text-secondary-600 mt-2">
                  Lágmarkseinkunn: 90% (45 af 50 rétt)
                </p>
              )}
            </div>

            {/* Score Circle */}
            <div className="relative w-48 h-48 mx-auto mb-6">
              <svg className="w-full h-full transform -rotate-90">
                <circle
                  cx="96"
                  cy="96"
                  r="88"
                  fill="none"
                  stroke="#e2e8f0"
                  strokeWidth="12"
                />
                <circle
                  cx="96"
                  cy="96"
                  r="88"
                  fill="none"
                  stroke={passed ? '#22c55e' : '#ef4444'}
                  strokeWidth="12"
                  strokeLinecap="round"
                  strokeDasharray={2 * Math.PI * 88}
                  strokeDashoffset={2 * Math.PI * 88 * (1 - percentage / 100)}
                  className="transition-all duration-1000 ease-out"
                />
              </svg>
              <div className="absolute inset-0 flex items-center justify-center">
                <div>
                  <div className="text-4xl font-bold text-secondary-900">{percentage}%</div>
                  <div className="text-sm text-secondary-500">{correctAnswers} / {sessionQuestions.length}</div>
                </div>
              </div>
            </div>

            {/* Stats Grid */}
            <div className="grid grid-cols-3 gap-4 mb-6">
              <div className="p-4 bg-success-50 rounded-xl">
                <div className="text-2xl font-bold text-success-600">{correctAnswers}</div>
                <div className="text-xs text-success-700">Rétt</div>
              </div>
              <div className="p-4 bg-danger-50 rounded-xl">
                <div className="text-2xl font-bold text-danger-600">{incorrectAnswers}</div>
                <div className="text-xs text-danger-700">Rangt</div>
              </div>
              <div className="p-4 bg-secondary-50 rounded-xl">
                <div className="text-2xl font-bold text-secondary-600">{sessionQuestions.length}</div>
                <div className="text-xs text-secondary-700">Alls</div>
              </div>
            </div>

            {/* Action Buttons */}
            <div className="flex flex-col sm:flex-row gap-3 justify-center">
              <button
                onClick={() => setShowReview(true)}
                className="btn-primary"
              >
                <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
                </svg>
                Fara yfir svör
              </button>
              <Link
                to={isExamMode ? '/exam' : '/practice'}
                className="btn-outline"
              >
                <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                </svg>
                Reyna aftur
              </Link>
              <Link to="/progress" className="btn-secondary">
                <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
                Skoða framvindu
              </Link>
            </div>
          </div>
        </div>

        {/* Category Breakdown */}
        {isExamMode && (
          <div className="max-w-2xl mx-auto mb-8">
            <div className="card">
              <div className="p-6 border-b border-secondary-200">
                <h3 className="text-lg font-semibold text-secondary-900">Árangur eftir flokkum</h3>
              </div>
              <div className="divide-y divide-secondary-200">
                {Object.entries(categoryStats).map(([category, stats]) => (
                  <div key={category} className="p-4 flex items-center justify-between">
                    <div>
                      <p className="font-medium text-secondary-900">{category}</p>
                      <p className="text-sm text-secondary-500">
                        {stats.correct} / {stats.total} rétt
                      </p>
                    </div>
                    <div className="w-32 h-2 bg-secondary-200 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-primary-600 rounded-full"
                        style={{ width: `${stats.total > 0 ? (stats.correct / stats.total) * 100 : 0}%` }}
                      />
                    </div>
                    <span className={`ml-3 font-medium ${stats.correct / stats.total >= 0.7 ? 'text-success-600' : 'text-warning-600'}`}>
                      {stats.total > 0 ? Math.round((stats.correct / stats.total) * 100) : 0}%
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Review Modal */}
        {showReview && (
          <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50 animate-fade-in">
            <div className="bg-white rounded-xl shadow-xl max-w-3xl w-full max-h-[90vh] overflow-hidden animate-slide-up">
              {/* Modal Header */}
              <div className="flex items-center justify-between p-4 border-b border-secondary-200 sticky top-0 bg-white z-10">
                <h3 className="text-lg font-semibold text-secondary-900">Yfirferð svara</h3>
                <button
                  onClick={() => setShowReview(false)}
                  className="p-2 rounded-lg hover:bg-secondary-100"
                >
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>

              {/* Modal Content */}
              <div className="p-4 overflow-y-auto max-h-[calc(90vh-120px)]">
                {sessionQuestions.map((question, index) => {
                  const result = getQuestionResult(index)
                  if (!result) return null

                  return (
                    <div key={question.id} className="mb-6 p-4 bg-secondary-50 rounded-xl">
                      <div className="flex items-start justify-between gap-4 mb-3">
                        <div className="flex items-center gap-3">
                          <span className={`w-8 h-8 rounded-full flex items-center justify-center font-medium ${
                            result.isCorrect ? 'bg-success-100 text-success-600' : 'bg-danger-100 text-danger-600'
                          }`}>
                            {index + 1}
                          </span>
                          <div>
                            <p className="font-medium text-secondary-900">{question.category || 'Almennt'}</p>
                            <p className="text-xs text-secondary-500">
                              {result.isCorrect ? 'Rétt' : 'Rangt'}
                            </p>
                          </div>
                        </div>
                        <span className={`badge ${result.isCorrect ? 'badge-success' : 'badge-danger'}`}>
                          {result.isCorrect ? '✓' : '✗'}
                        </span>
                      </div>

                      <p className="text-secondary-900 mb-3">{question.question}</p>
                      <ProposedAnswer answer={question.proposed_answer} className="mb-3" />

                      <div className="grid grid-cols-2 gap-3 mb-3">
                        <div className={`p-3 rounded-lg text-center ${result.userAnswer === true ? 'bg-primary-50 border border-primary-200' : 'bg-white border border-secondary-200'}`}>
                          <p className="text-sm text-secondary-500">Þitt svar</p>
                          <p className="font-medium text-secondary-900">Rétt</p>
                        </div>
                        <div className={`p-3 rounded-lg text-center ${result.userAnswer === false ? 'bg-primary-50 border border-primary-200' : 'bg-white border border-secondary-200'}`}>
                          <p className="text-sm text-secondary-500">Þitt svar</p>
                          <p className="font-medium text-secondary-900">Rangt</p>
                        </div>
                      </div>

                      <div className="p-3 rounded-lg bg-success-50 border border-success-200">
                        <p className="text-sm text-success-700 font-medium">Rétt svar: {result.correctAnswer ? 'Rétt' : 'Rangt'}</p>
                      </div>

                      <div className="mt-3 p-3 rounded-lg bg-secondary-100">
                        <p className="text-sm text-secondary-700">
                          <strong>Skýring:</strong> {question.explanation}
                        </p>
                      </div>
                    </div>
                  )
                })}
              </div>

              {/* Modal Footer */}
              <div className="p-4 border-t border-secondary-200 sticky bottom-0 bg-white">
                <div className="flex items-center justify-between">
                  <button
                    onClick={() => setReviewIndex(Math.max(0, reviewIndex - 1))}
                    disabled={reviewIndex === 0}
                    className="btn-secondary"
                  >
                    Fyrri
                  </button>
                  <span className="text-sm text-secondary-500">
                    Spurning {reviewIndex + 1} af {sessionQuestions.length}
                  </span>
                  <button
                    onClick={() => setReviewIndex(Math.min(sessionQuestions.length - 1, reviewIndex + 1))}
                    disabled={reviewIndex === sessionQuestions.length - 1}
                    className="btn-secondary"
                  >
                    Næsta
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default Results