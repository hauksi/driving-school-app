import React, { useEffect, useState, useCallback } from 'react'
import { useNavigate, useLocation } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { 
  setSession, 
  setCurrentQuestionIndex, 
  addAnswer, 
  clearSession,
  startTimer, 
  pauseTimer, 
  tickTimer, 
  submitAnswer as submitAnswerThunk,
  updateTestSession 
} from '../store/slices/testSessionSlice'
import { formatTime } from '../utils/helpers'
import QuestionImage from '../components/QuestionImage'
import ProposedAnswer from '../components/ProposedAnswer'

const Quiz = () => {
  const navigate = useNavigate()
  const location = useLocation()
  const dispatch = useAppDispatch()
  
  const { questions, isLoading: questionsLoading } = useAppSelector((state) => state.questions)
  const { 
    session, 
    currentQuestionIndex, 
    answers, 
    timer, 
    isLoading: sessionLoading 
  } = useAppSelector((state) => state.testSession)
  const [showFeedback, setShowFeedback] = useState(false)
  const [selectedAnswer, setSelectedAnswer] = useState(null)
  const [feedbackData, setFeedbackData] = useState(null)
  const [isSubmitting, setIsSubmitting] = useState(false)

  // Determine mode from URL
  const isPracticeMode = location.pathname.includes('practice')
  const isExamMode = location.pathname.includes('exam')

  // Initialize session on mount
  useEffect(() => {
    if (questions.length === 0) return

    if (isExamMode) {
      if (!session) {
        // No backend session (e.g. direct navigation) — fall back to a local
        // exam session so the quiz is still usable.
        dispatch(setSession({
          mode: 'exam',
          categoryId: null,
          questions: questions.slice(0, 50),
          timer_duration: timer.duration || 30 * 60,
        }))
        dispatch(startTimer())
      } else if (!session.questions) {
        // Session exists from the backend but the questions were fetched
        // separately — attach them and tag the mode for the results screen.
        dispatch(setSession({
          ...session,
          mode: 'exam',
          questions: questions.slice(0, 50),
        }))
      }
      // Timer duration was chosen on the Exam screen (setTimerDuration).
    } else if (!session) {
      // Practice mode - create local session
      dispatch(setSession({
        mode: 'practice',
        categoryId: null,
        questions: questions.slice(),
        timer_duration: 0,
      }))
    }
  }, [questions, session, dispatch, isExamMode, timer.duration])

  const handleTimeUp = useCallback(() => {
    // Calculate final score (answers are keyed by question id)
    const sessionQuestions = session?.questions || []
    const score = sessionQuestions.filter((q) => answers[q.id] === q.answer).length
    const total = sessionQuestions.length || 1
    const passed = score >= Math.ceil(sessionQuestions.length * 0.9) // 90% pass

    if (session?.id) {
      dispatch(updateTestSession({
        sessionId: session.id,
        data: {
          completed_at: new Date().toISOString(),
          questions_answered: sessionQuestions.length,
          questions_correct: score,
          score: Math.round((score / total) * 100),
          passed,
        }
      }))
    }

    navigate('/results')
  }, [session, answers, dispatch, navigate])

  // Timer effect
  useEffect(() => {
    if (!timer.isRunning || timer.remaining <= 0) return

    const interval = setInterval(() => {
      dispatch(tickTimer())
    }, 1000)

    // Auto-submit when time runs out
    if (timer.remaining === 1) {
      dispatch(pauseTimer())
      handleTimeUp()
    }

    return () => clearInterval(interval)
  }, [timer.isRunning, timer.remaining, dispatch, handleTimeUp, session, answers, navigate])

  const currentQuestion = session?.questions?.[currentQuestionIndex]

  const recordAnswer = async (answer) => {
    if (!currentQuestion || answer === null || answer === undefined || isSubmitting) return

    setIsSubmitting(true)
    try {
      const response = await dispatch(submitAnswerThunk({
        question: currentQuestion,
        answer,
      })).unwrap()

      setFeedbackData({
        isCorrect: response.is_correct,
        correctAnswer: response.correct_answer,
        explanation: response.explanation,
      })

      // Record the answer locally, keyed by question id (order-independent).
      dispatch(addAnswer({ questionId: currentQuestion.id, answer }))

      if (isPracticeMode) {
        // Instant feedback — the user advances with "Next Question".
        setShowFeedback(true)
      } else if (currentQuestionIndex < (session?.questions?.length || 0) - 1) {
        // Exam mode — no explanation, move straight to the next question.
        dispatch(setCurrentQuestionIndex(currentQuestionIndex + 1))
        setSelectedAnswer(null)
      } else {
        navigate('/results')
      }
    } catch (error) {
      console.error('Failed to submit answer:', error)
    } finally {
      setIsSubmitting(false)
    }
  }

  const handleAnswer = (answer) => {
    if (showFeedback || isSubmitting || !currentQuestion) return

    setSelectedAnswer(answer)
    // Practice mode gives instant feedback: record the answer on selection.
    if (isPracticeMode) {
      recordAnswer(answer)
    }
  }

  const handleSubmitAnswer = () => {
    recordAnswer(selectedAnswer)
  }

  const handleNextQuestion = () => {
    if (currentQuestionIndex < (session?.questions?.length || 0) - 1) {
      dispatch(setCurrentQuestionIndex(currentQuestionIndex + 1))
      setShowFeedback(false)
      setSelectedAnswer(null)
      setFeedbackData(null)
    } else {
      navigate('/results')
    }
  }

  const handlePreviousQuestion = () => {
    if (currentQuestionIndex > 0) {
      dispatch(setCurrentQuestionIndex(currentQuestionIndex - 1))
      setShowFeedback(false)
      setSelectedAnswer(null)
      setFeedbackData(null)
    }
  }

  if (questionsLoading || sessionLoading || !currentQuestion) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-secondary-50">
        <div className="text-center">
          <svg className="animate-spin h-12 w-12 text-primary-600 mx-auto mb-4" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
          </svg>
          <p className="text-secondary-600">Hleð spurningu…</p>
        </div>
      </div>
    )
  }

  const totalQuestions = session?.questions?.length || 0
  const progress = totalQuestions > 0 ? ((currentQuestionIndex) / totalQuestions) * 100 : 0

  // Timer display
  const getTimerClass = () => {
    if (!isExamMode) return 'timer normal'
    const remaining = timer.remaining
    const total = timer.duration
    if (remaining <= total * 0.1) return 'timer danger'
    if (remaining <= total * 0.25) return 'timer warning'
    return 'timer normal'
  }

  return (
    <div className="min-h-screen bg-secondary-50">
      {/* Header with progress and timer */}
      <header className="bg-white border-b border-secondary-200 sticky top-0 z-30">
        <div className="container-main">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-4">
              <span className="text-sm font-medium text-secondary-700">
                {isPracticeMode ? 'Æfing' : 'Prófæfing'}
              </span>
              <div className="w-48 hidden sm:block">
                <div className="progress-bar">
                  <div 
                    className="progress-bar-fill" 
                    style={{ width: `${progress}%` }}
                  />
                </div>
              </div>
              <span className="text-sm text-secondary-500 hidden sm:block">
                Spurning {currentQuestionIndex + 1} af {totalQuestions}
              </span>
            </div>

            {isExamMode && (
              <div className={`${getTimerClass()}`}>
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                {formatTime(timer.remaining)}
              </div>
            )}
          </div>
        </div>
      </header>

      <main className="container-main py-8">
        <div className="max-w-3xl mx-auto">
          {/* Question Card */}
          <div className="card animate-fade-in">
            <div className="p-6">
              {/* Question Header */}
              <div className="mb-6">
                <div className="flex items-center justify-between gap-4 mb-4">
                  <span className="badge badge-primary">
                    {currentQuestion.category || 'Almennt'}
                  </span>
                  <span className="badge badge-secondary">
                    {({ easy: 'Létt', medium: 'Miðlungs', hard: 'Erfið' })[currentQuestion.difficulty] || 'Miðlungs'}
                  </span>
                </div>
                
                <h2 className="text-xl lg:text-2xl font-semibold text-secondary-900 leading-relaxed">
                  {currentQuestion.question}
                </h2>
              </div>

              {/* Question Image */}
              <QuestionImage imageRef={currentQuestion.image_ref} />

              <ProposedAnswer answer={currentQuestion.proposed_answer} className="mb-6" />

              {/* Answer Options */}
              <div className="space-y-3 mb-6">
                {[
                  { value: true, label: 'Rétt', icon: 'check' },
                  { value: false, label: 'Rangt', icon: 'x' },
                ].map((option) => (
                  <button
                    key={option.value}
                    onClick={() => handleAnswer(option.value)}
                    disabled={showFeedback || isSubmitting}
                    className={`answer-option w-full ${
                      selectedAnswer === option.value ? 'selected' : ''
                    } ${
                      showFeedback && 
                      option.value === feedbackData?.correctAnswer 
                        ? 'correct' 
                        : ''
                    } ${
                      showFeedback && 
                      selectedAnswer === option.value && 
                      selectedAnswer !== feedbackData?.correctAnswer 
                        ? 'incorrect' 
                        : ''
                    } ${(showFeedback || isSubmitting) ? 'disabled' : ''}`}
                  >
                    <div className="flex items-center justify-between">
                      <span className="font-medium">{option.label}</span>
                      {showFeedback && selectedAnswer === option.value && (
                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                        </svg>
                      )}
                      {showFeedback && option.value === feedbackData?.correctAnswer && selectedAnswer !== option.value && (
                        <svg className="w-5 h-5 text-success-600" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                        </svg>
                      )}
                    </div>
                  </button>
                ))}

                {/* Submit Button (for exam mode) */}
                {isExamMode && !showFeedback && (
                  <button
                    onClick={handleSubmitAnswer}
                    disabled={selectedAnswer === null || isSubmitting}
                    className="btn-primary w-full py-3 disabled:opacity-50"
                  >
                    {isSubmitting ? 'Sendi…' : 'Staðfesta svar'}
                  </button>
                )}
              </div>

              {/* Feedback Section (Practice Mode) */}
              {isPracticeMode && showFeedback && feedbackData && (
                <div className={`p-4 rounded-xl ${feedbackData.isCorrect ? 'bg-success-50 border border-success-200' : 'bg-danger-50 border border-danger-200'}`}>
                  <div className="flex items-start gap-3">
                    <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${feedbackData.isCorrect ? 'bg-success-100 text-success-600' : 'bg-danger-100 text-danger-600'}`}>
                      {feedbackData.isCorrect ? (
                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                        </svg>
                      ) : (
                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                        </svg>
                      )}
                    </div>
                    <div className="flex-1">
                      <h4 className={`font-semibold ${feedbackData.isCorrect ? 'text-success-800' : 'text-danger-800'}`}>
                        {feedbackData.isCorrect ? 'Rétt!' : 'Rangt'}
                      </h4>
                      <p className="text-sm mt-1 text-secondary-700">
                        Rétt svar er: <strong>{feedbackData.correctAnswer ? 'Rétt' : 'Rangt'}</strong>
                      </p>
                      <p className="text-sm mt-2 text-secondary-600">{feedbackData.explanation}</p>
                    </div>
                  </div>
                </div>
              )}

              {/* Navigation */}
              <div className="flex items-center justify-between pt-4 border-t border-secondary-200">
                <button
                  onClick={handlePreviousQuestion}
                  disabled={currentQuestionIndex === 0}
                  className="btn-ghost"
                >
                  <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
                  </svg>
                  Fyrri
                </button>

                <div className="flex items-center gap-2 text-sm text-secondary-500">
                  <span>{currentQuestionIndex + 1} / {totalQuestions}</span>
                </div>

                {isPracticeMode && showFeedback ? (
                  <button
                    onClick={handleNextQuestion}
                    className="btn-primary"
                  >
                    Næsta spurning
                    <svg className="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                  </button>
                ) : isExamMode && !showFeedback ? (
                  <button
                    onClick={handleSubmitAnswer}
                    disabled={selectedAnswer === null || isSubmitting}
                    className="btn-primary"
                  >
                    Ljúka prófi
                    <svg className="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                  </button>
                ) : (
                  <button
                    onClick={handleNextQuestion}
                    className="btn-primary"
                  >
                    Næsta spurning
                    <svg className="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                  </button>
                )}
              </div>
            </div>
          </div>

          {/* Question Navigator (Exam Mode) */}
          {isExamMode && (
            <div className="card mt-6 animate-slide-up">
              <div className="p-4 border-b border-secondary-200">
                <h3 className="font-medium text-secondary-900">Yfirlit spurninga</h3>
              </div>
              <div className="p-4">
                <div className="grid grid-cols-10 gap-2">
                  {session?.questions?.map((q, idx) => (
                    <button
                      key={q.id}
                      onClick={() => {
                        dispatch(setCurrentQuestionIndex(idx))
                        setShowFeedback(false)
                        setSelectedAnswer(null)
                        setFeedbackData(null)
                      }}
                      className={`w-10 h-10 rounded-lg font-medium transition-colors ${
                        idx === currentQuestionIndex
                          ? 'bg-primary-600 text-white'
                          : answers[q.id] !== undefined
                          ? 'bg-success-50 text-success-700 border border-success-200'
                          : 'bg-secondary-50 text-secondary-600 hover:bg-secondary-100'
                      }`}
                    >
                      {idx + 1}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Exit Button */}
          <div className="mt-6 text-center">
            <button
              onClick={() => {
                if (isExamMode && timer.isRunning) {
                  dispatch(pauseTimer())
                }
                if (confirm('Ertu viss um að þú viljir hætta? Svörin þín glatast.')) {
                  dispatch(clearSession())
                  navigate(isPracticeMode ? '/practice' : '/exam')
                } else if (isExamMode) {
                  dispatch(startTimer())
                }
              }}
              className="btn-ghost text-sm"
            >
              Hætta {isPracticeMode ? 'æfingu' : 'prófi'}
            </button>
          </div>
        </div>
      </main>
    </div>
  )
}

export default Quiz