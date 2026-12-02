import React, { useEffect, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { fetchCategories, fetchRandomQuestions } from '../store/slices/questionsSlice'
import { fetchOverallProgress } from '../store/slices/progressSlice'
import { openModal } from '../store/slices/uiSlice'

const Practice = () => {
  const dispatch = useAppDispatch()
  const navigate = useNavigate()
  const { categories, isLoading: questionsLoading } = useAppSelector((state) => state.questions)
  const { overall } = useAppSelector((state) => state.progress)
  const { isAuthenticated } = useAppSelector((state) => state.auth)
  const [searchParams] = useSearchParams()
  // The progress page links here as /practice?category=<id>; preselect it.
  const [selectedCategory, setSelectedCategory] = useState(() => {
    const id = Number(searchParams.get('category'))
    return Number.isInteger(id) && id > 0 ? id : null
  })
  const [questionCount, setQuestionCount] = useState(10)
  const [isStarting, setIsStarting] = useState(false)

  useEffect(() => {
    dispatch(fetchCategories())
    // Progress is per-user; only ask for it when signed in (it 401s otherwise).
    if (isAuthenticated) dispatch(fetchOverallProgress())
  }, [dispatch, isAuthenticated])

  const handleStartPractice = async () => {
    if (isStarting) return
    // Quizzes save answers to the user's account, so ask them to sign in first
    // instead of navigating to a protected route that bounces them home.
    if (!isAuthenticated) {
      dispatch(openModal('login'))
      return
    }
    setIsStarting(true)
    try {
      await dispatch(fetchRandomQuestions({
        category: selectedCategory,
        count: questionCount,
      })).unwrap()
      navigate('/quiz/practice')
    } catch (error) {
      console.error('Failed to start practice:', error)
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
          <h1 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-2">Æfingar</h1>
          <p className="text-secondary-600 text-lg">
            Veldu flokk og fjölda spurninga. Þú færð strax að vita hvort svarið er rétt, ásamt skýringu.
          </p>
        </div>

        {/* Category Selection */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Categories List */}
          <div className="lg:col-span-1">
            <div className="card overflow-hidden">
              <div className="p-4 border-b border-secondary-200">
                <h2 className="text-lg font-semibold text-secondary-900">Veldu flokk</h2>
              </div>
              <div className="divide-y divide-secondary-200">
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
                      <div className="flex items-center justify-between text-xs text-secondary-500">
                        <span>{category.question_count} spurningar</span>
                        {progress.answered > 0 && (
                          <span className={`font-medium ${progress.accuracy >= 70 ? 'text-success-600' : progress.accuracy >= 50 ? 'text-warning-600' : 'text-danger-600'}`}>
                            {progress.accuracy}% rétt
                          </span>
                        )}
                      </div>
                      {progress.answered > 0 && (
                        <div className="mt-2 h-1.5 bg-secondary-200 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-primary-600 rounded-full transition-all duration-300"
                            style={{ width: `${progress.accuracy}%` }}
                          />
                        </div>
                      )}
                    </button>
                  )
                })}
              </div>
              {categories.length === 0 && !questionsLoading && (
                <div className="p-8 text-center text-secondary-500">
                  Engir flokkar tiltækir
                </div>
              )}
            </div>

            {/* Question Count */}
            <div className="card mt-4 p-4">
              <h3 className="font-medium text-secondary-900 mb-3">Fjöldi spurninga</h3>
              <div className="space-y-2">
                {[5, 10, 15, 20].map((count) => (
                  <button
                    key={count}
                    onClick={() => setQuestionCount(count)}
                    className={`w-full p-3 rounded-lg text-left transition-colors ${
                      questionCount === count
                        ? 'bg-primary-50 border border-primary-200'
                        : 'hover:bg-secondary-50 border border-secondary-200'
                    }`}
                  >
                    <div className="flex items-center justify-between">
                      <span className="font-medium text-secondary-900">{count} spurningar</span>
                      <span className="text-sm text-secondary-500">
                        ~{Math.ceil(count * 1.5)} min
                      </span>
                    </div>
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Preview / Start */}
          <div className="lg:col-span-2">
            <div className="card h-full">
              {selectedCategory ? (
                <>
                  <div className="p-6 border-b border-secondary-200">
                    <div className="flex items-start justify-between gap-4">
                      <div>
                        <h2 className="text-xl font-semibold text-secondary-900">
                          {selectedCategoryData?.name_icelandic}
                        </h2>
                        <p className="text-sm text-secondary-500 mt-2">{selectedCategoryData?.focus}</p>
                      </div>
                      <div className="flex items-center gap-4 text-sm text-secondary-500">
                        <span>{selectedCategoryData?.question_count} spurningar í boði</span>
                        <span>•</span>
                        <span>{questionCount} valdar</span>
                      </div>
                    </div>
                  </div>

                  <div className="p-6">
                    <div className="space-y-4 mb-6">
                      <div>
                        <h3 className="font-medium text-secondary-900 mb-3">Framvinda þín í þessum flokki</h3>
                        {selectedCategoryProgress && (
                          <div className="grid grid-cols-3 gap-4">
                            <div className="text-center p-4 bg-secondary-50 rounded-xl">
                              <div className="text-2xl font-bold text-secondary-900">{selectedCategoryProgress.answered}</div>
                              <div className="text-xs text-secondary-500">Svarað</div>
                            </div>
                            <div className="text-center p-4 bg-secondary-50 rounded-xl">
                              <div className="text-2xl font-bold text-success-600">{selectedCategoryProgress.correct}</div>
                              <div className="text-xs text-secondary-500">Rétt</div>
                            </div>
                            <div className="text-center p-4 bg-secondary-50 rounded-xl">
                              <div className="text-2xl font-bold text-primary-600">{selectedCategoryProgress.accuracy}%</div>
                              <div className="text-xs text-secondary-500">Hlutfall rétt</div>
                            </div>
                          </div>
                        )}
                        {selectedCategoryProgress && selectedCategoryProgress.answered > 0 && (
                          <div className="mt-4 h-2 bg-secondary-200 rounded-full overflow-hidden">
                            <div
                              className="h-full bg-primary-600 rounded-full transition-all duration-300"
                              style={{ width: `${selectedCategoryProgress.accuracy}%` }}
                            />
                          </div>
                        )}
                      </div>
                    </div>

                    <button
                      onClick={handleStartPractice}
                      disabled={isStarting || questionsLoading}
                      className="btn-primary w-full py-3 text-lg"
                    >
                      {isStarting ? (
                        <span className="flex items-center justify-center gap-2">
                          <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                          </svg>
                          Hef æfingu…
                        </span>
                      ) : (
                        `Hefja æfingu (${questionCount} spurningar)`
                      )}
                    </button>

                    <p className="text-center text-sm text-secondary-500 mt-4">
                      Svar strax • Skýringar • Engin tímamörk
                    </p>
                  </div>
                </>
              ) : (
                <div className="flex items-center justify-center h-96">
                  <div className="text-center">
                    <svg className="w-16 h-16 text-secondary-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
                    </svg>
                    <h3 className="text-lg font-medium text-secondary-900 mb-2">Veldu flokk</h3>
                    <p className="text-secondary-500">Veldu flokk til vinstri til að byrja að æfa</p>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Info Section */}
        <div className="mt-12 grid grid-cols-1 md:grid-cols-3 gap-6">
          {[
            {
              icon: 'check-circle',
              title: 'Svar strax',
              description: 'Sjáðu strax hvort svarið er rétt, með ítarlegri skýringu.',
            },
            {
              icon: 'book-open',
              title: 'Lærðu á þínum hraða',
              description: 'Engin tímapressa. Einbeittu þér að því að skilja hvert atriði vel.',
            },
            {
              icon: 'target',
              title: 'Markviss æfing',
              description: 'Veldu ákveðna flokka til að vinna í veiku blettunum.',
            },
          ].map((item) => (
            <div key={item.title} className="card p-6 text-center">
              <div className="w-12 h-12 rounded-xl bg-primary-100 text-primary-600 flex items-center justify-center mx-auto mb-4">
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  {item.icon === 'check-circle' && (
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  )}
                  {item.icon === 'book-open' && (
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                  )}
                  {item.icon === 'target' && (
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                  )}
                </svg>
              </div>
              <h3 className="font-semibold text-secondary-900 mb-2">{item.title}</h3>
              <p className="text-secondary-600 text-sm">{item.description}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Practice