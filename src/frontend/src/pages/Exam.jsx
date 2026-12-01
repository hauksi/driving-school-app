import React, { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { fetchCategories, fetchRandomQuestions } from '../store/slices/questionsSlice'
import { fetchOverallProgress } from '../store/slices/progressSlice'
import { createTestSession, setTimerDuration } from '../store/slices/testSessionSlice'

const Exam = () => {
  const dispatch = useAppDispatch()
  const navigate = useNavigate()
  const { categories, isLoading: questionsLoading } = useAppSelector((state) => state.questions)
  const { overall } = useAppSelector((state) => state.progress)
  const { isAuthenticated } = useAppSelector((state) => state.auth)
  const [selectedCategory, setSelectedCategory] = useState(null)
  const [examDuration, setExamDuration] = useState(30)
  const [isStarting, setIsStarting] = useState(false)

  useEffect(() => {
    dispatch(fetchCategories())
    dispatch(fetchOverallProgress())
  }, [dispatch])

  const handleStartExam = async () => {
    if (isStarting) return
    setIsStarting(true)
    try {
      await dispatch(createTestSession({
        categoryId: selectedCategory,
        language: 'en',
      })).unwrap()

      // Honour the duration chosen above (createTestSession defaults to 30 min).
      dispatch(setTimerDuration(examDuration * 60))

      await dispatch(fetchRandomQuestions({
        category: selectedCategory,
        count: 50,
      })).unwrap()

      navigate('/quiz/exam')
    } catch (error) {
      console.error('Failed to start exam:', error)
    } finally {
      setIsStarting(false)
    }
  }

  const getCategoryProgress = (categoryId) => {
    if (!overall?.categories) return { answered: 0, correct: 0, accuracy: 0 }
    const cat = overall.categories.find((c) => c.category_id === categoryId)
    if (!cat) return { answered: 0, correct: 0, accuracy: 0 }
    const accuracy = cat.questions_answered > 0
      ? Math.round((cat.questions_correct / cat.questions_answered) * 100)
      : 0
    return {
      answered: cat.questions_answered,
      correct: cat.questions_correct,
      accuracy,
    }
  }

  const selectedCategoryData = selectedCategory ? categories.find(c => c.id === selectedCategory) : null
  const selectedCategoryProgress = selectedCategory ? getCategoryProgress(selectedCategory) : null

  return (
    <div className="min-h-screen bg-secondary-50">
      <div className="container-main py-8 lg:py-12">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-2">Mock Exam</h1>
          <p className="text-secondary-600 text-lg">
            Take a full timed exam simulation. 50 questions, 30 minutes. Pass mark: 90%.
          </p>
        </div>

        {/* Warning Banner */}
        <div className="mb-8 p-4 bg-warning-50 border border-warning-200 rounded-xl">
          <div className="flex items-start gap-3">
            <svg className="w-5 h-5 text-warning-600 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
            </svg>
            <div className="flex-1">
              <h3 className="font-medium text-warning-800 mb-1">Exam Rules</h3>
              <ul className="text-warning-700 text-sm space-y-1">
                <li>• 50 questions, 30 minutes (timer cannot be paused)</li>
                <li>• Pass mark: 90% (45/50 correct answers)</li>
                <li>• No explanations shown during the exam</li>
                <li>• Results and review available after completion</li>
                <li>• Requires authentication to save results</li>
              </ul>
            </div>
          </div>
        </div>

        {/* Exam Configuration */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Categories List */}
          <div className="lg:col-span-1">
            <div className="card overflow-hidden">
              <div className="p-4 border-b border-secondary-200">
                <h2 className="text-lg font-semibold text-secondary-900">Select Category</h2>
                <p className="text-sm text-secondary-500 mt-1">Or choose all categories for full exam</p>
              </div>
              <div className="divide-y divide-secondary-200">
                <button
                  onClick={() => setSelectedCategory(null)}
                  className={`w-full p-4 text-left transition-colors ${
                    selectedCategory === null
                      ? 'bg-primary-50 border-l-4 border-primary-500'
                      : 'hover:bg-secondary-50'
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <span className="font-medium text-secondary-900">All Categories</span>
                    {selectedCategory === null && (
                      <svg className="w-5 h-5 text-primary-500 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                    )}
                  </div>
                  <p className="text-sm text-secondary-500 mt-1">Full exam with questions from all categories</p>
                </button>
                {categories.map((category) => {
                  const progress = getCategoryProgress(category.id)
                  return (
                    <button
                      key={category.id}
                      onClick={() => setSelectedCategory(category.id)}
                      className={`w-full p-4 text-left transition-colors ${
                        selectedCategory === category.id
                          ? 'bg-primary-50 border-l-4 border-primary-500'
                          : 'hover:bg-secondary-50'
                      }`}
                    >
                      <div className="flex items-center justify-between mb-2">
                        <h3 className="font-medium text-secondary-900 truncate pr-2">
                          {category.name_icelandic}
                        </h3>
                        {selectedCategory === category.id && (
                          <svg className="w-5 h-5 text-primary-500 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                            <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                          </svg>
                        )}
                      </div>
                      <p className="text-sm text-secondary-500 mb-2">{category.name}</p>
                      <div className="flex items-center justify-between text-xs text-secondary-500">
                        <span>{category.question_count} questions available</span>
                        {progress.answered > 0 && (
                          <span className={`font-medium ${progress.accuracy >= 70 ? 'text-success-600' : progress.accuracy >= 50 ? 'text-warning-600' : 'text-danger-600'}`}>
                            {progress.accuracy}% accuracy
                          </span>
                        )}
                      </div>
                    </button>
                  )
                })}
              </div>
            </div>

            {/* Exam Duration */}
            <div className="card mt-4 p-4">
              <h3 className="font-medium text-secondary-900 mb-3">Exam Duration</h3>
              <div className="space-y-2">
                {[20, 30, 40].map((duration) => (
                  <button
                    key={duration}
                    onClick={() => setExamDuration(duration)}
                    className={`w-full p-3 rounded-lg text-left transition-colors ${
                      examDuration === duration
                        ? 'bg-primary-50 border border-primary-200'
                        : 'hover:bg-secondary-50 border border-secondary-200'
                    }`}
                  >
                    <div className="flex items-center justify-between">
                      <span className="font-medium text-secondary-900">{duration} minutes</span>
                      {examDuration === duration && (
                        <svg className="w-5 h-5 text-primary-500" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                        </svg>
                      )}
                    </div>
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Preview / Start */}
          <div className="lg:col-span-2">
            <div className="card h-full">
              {selectedCategory !== undefined ? (
                <>
                  <div className="p-6 border-b border-secondary-200">
                    <div className="flex items-start justify-between gap-4">
                      <div>
                        <h2 className="text-xl font-semibold text-secondary-900">
                          {selectedCategoryData ? selectedCategoryData.name_icelandic : 'Full Exam (All Categories)'}
                        </h2>
                        <p className="text-secondary-600 mt-1">{selectedCategoryData ? selectedCategoryData.name : 'Complete Icelandic driving theory test'}</p>
                        {selectedCategoryData && <p className="text-sm text-secondary-500 mt-2">{selectedCategoryData.focus}</p>}
                      </div>
                      <div className="flex items-center gap-4 text-sm text-secondary-500">
                        <span>50 questions</span>
                        <span>•</span>
                        <span>{examDuration} minutes</span>
                      </div>
                    </div>
                  </div>

                  <div className="p-6">
                    {selectedCategoryData && selectedCategoryProgress && (
                      <div className="mb-6">
                        <h3 className="font-medium text-secondary-900 mb-3">Your Progress in This Category</h3>
                        <div className="grid grid-cols-3 gap-4">
                          <div className="text-center p-4 bg-secondary-50 rounded-xl">
                            <div className="text-2xl font-bold text-secondary-900">{selectedCategoryProgress.answered}</div>
                            <div className="text-xs text-secondary-500">Answered</div>
                          </div>
                          <div className="text-center p-4 bg-secondary-50 rounded-xl">
                            <div className="text-2xl font-bold text-success-600">{selectedCategoryProgress.correct}</div>
                            <div className="text-xs text-secondary-500">Correct</div>
                          </div>
                          <div className="text-center p-4 bg-secondary-50 rounded-xl">
                            <div className="text-2xl font-bold text-primary-600">{selectedCategoryProgress.accuracy}%</div>
                            <div className="text-xs text-secondary-500">Accuracy</div>
                          </div>
                        </div>
                        {selectedCategoryProgress.answered > 0 && (
                          <div className="mt-4 h-2 bg-secondary-200 rounded-full overflow-hidden">
                            <div
                              className="h-full bg-primary-600 rounded-full transition-all duration-300"
                              style={{ width: `${selectedCategoryProgress.accuracy}%` }}
                            />
                          </div>
                        )}
                      </div>
                    )}

                    {!isAuthenticated ? (
                      <div className="mb-6 p-4 bg-secondary-50 rounded-xl">
                        <div className="flex items-center gap-3">
                          <svg className="w-6 h-6 text-warning-500 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                            <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                          </svg>
                          <div>
                            <h4 className="font-medium text-secondary-900">Login Required</h4>
                            <p className="text-sm text-secondary-600">You need to be logged in to save exam results and track progress.</p>
                          </div>
                        </div>
                        <div className="mt-3 flex gap-2">
                          <Link to="/login" className="btn-primary text-sm flex-1">Login</Link>
                          <Link to="/register" className="btn-outline text-sm flex-1">Register</Link>
                        </div>
                      </div>
                    ) : null}

                    <button
                      onClick={handleStartExam}
                      disabled={isStarting || questionsLoading || !isAuthenticated}
                      className="btn-primary w-full py-3 text-lg"
                    >
                      {isStarting ? (
                        <span className="flex items-center justify-center gap-2">
                          <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                          </svg>
                          Starting Exam...
                        </span>
                      ) : (
                        'Start Mock Exam (50 Questions)'
                      )}
                    </button>

                    <p className="text-center text-sm text-secondary-500 mt-4">
                      Timed exam • No explanations during test • Results & review after completion
                    </p>
                  </div>
                </>
              ) : (
                <div className="flex items-center justify-center h-96">
                  <div className="text-center">
                    <svg className="w-16 h-16 text-secondary-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    <h3 className="text-lg font-medium text-secondary-900 mb-2">Select a Category</h3>
                    <p className="text-secondary-500">Choose a category or "All Categories" to start the exam</p>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Exam Tips */}
        <div className="mt-12">
          <h2 className="text-2xl font-bold text-secondary-900 mb-6 text-center">Exam Preparation Tips</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {[
              {
                title: 'Study Road Signs',
                description: 'Road signs make up a significant portion of the exam. Review all series thoroughly.',
              },
              {
                title: 'Practice Timed Tests',
                description: 'Use practice mode with a timer to build speed and confidence under pressure.',
              },
              {
                title: 'Focus on Weak Areas',
                description: 'Check your progress dashboard to identify categories where you need more practice.',
              },
              {
                title: 'Read Carefully',
                description: 'Exam questions often have subtle details. Read each question twice before answering.',
              },
            ].map((tip) => (
              <div key={tip.title} className="card p-6">
                <h3 className="font-semibold text-secondary-900 mb-2">{tip.title}</h3>
                <p className="text-secondary-600 text-sm">{tip.description}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

export default Exam