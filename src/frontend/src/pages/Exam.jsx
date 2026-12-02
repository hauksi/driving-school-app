import React, { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { fetchCategories, fetchRandomQuestions } from '../store/slices/questionsSlice'
import { fetchOverallProgress } from '../store/slices/progressSlice'
import { openModal } from '../store/slices/uiSlice'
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
    // Progress is per-user; only ask for it when signed in (it 401s otherwise).
    if (isAuthenticated) dispatch(fetchOverallProgress())
  }, [dispatch, isAuthenticated])

  const handleStartExam = async () => {
    if (isStarting) return
    // Quizzes save answers to the user's account, so ask them to sign in first
    // instead of navigating to a protected route that bounces them home.
    if (!isAuthenticated) {
      dispatch(openModal('login'))
      return
    }
    setIsStarting(true)
    try {
      await dispatch(createTestSession({
        categoryId: selectedCategory,
        language: 'is',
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
          <h1 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-2">Prófæfing</h1>
          <p className="text-secondary-600 text-lg">
            Tímasett eftirlíking af bóklega prófinu. 50 spurningar, lágmarkseinkunn 90%.
          </p>
        </div>

        {/* Warning Banner */}
        <div className="mb-8 p-4 bg-warning-50 border border-warning-200 rounded-xl">
          <div className="flex items-start gap-3">
            <svg className="w-5 h-5 text-warning-600 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
            </svg>
            <div className="flex-1">
              <h3 className="font-medium text-warning-800 mb-1">Reglur prófsins</h3>
              <ul className="text-warning-700 text-sm space-y-1">
                <li>• 50 spurningar, tímamörk eftir vali (ekki hægt að stöðva klukkuna)</li>
                <li>• Lágmarkseinkunn: 90% (45 af 50 rétt)</li>
                <li>• Engar skýringar birtast meðan á prófi stendur</li>
                <li>• Niðurstöður og yfirferð að prófi loknu</li>
                <li>• Þú þarft að vera innskráð(ur) til að vista niðurstöður</li>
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
                <h2 className="text-lg font-semibold text-secondary-900">Veldu flokk</h2>
                <p className="text-sm text-secondary-500 mt-1">Eða veldu alla flokka fyrir heilt próf</p>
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
                    <span className="font-medium text-secondary-900">Allir flokkar</span>
                    {selectedCategory === null && (
                      <svg className="w-5 h-5 text-primary-500 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                    )}
                  </div>
                  <p className="text-sm text-secondary-500 mt-1">Heilt próf með spurningum úr öllum flokkum</p>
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
                      <div className="flex items-center justify-between text-xs text-secondary-500">
                        <span>{category.question_count} spurningar í boði</span>
                        {progress.answered > 0 && (
                          <span className={`font-medium ${progress.accuracy >= 70 ? 'text-success-600' : progress.accuracy >= 50 ? 'text-warning-600' : 'text-danger-600'}`}>
                            {progress.accuracy}% rétt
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
              <h3 className="font-medium text-secondary-900 mb-3">Lengd prófs</h3>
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
                      <span className="font-medium text-secondary-900">{duration} mínútur</span>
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
                          {selectedCategoryData ? selectedCategoryData.name_icelandic : 'Heilt próf (allir flokkar)'}
                        </h2>
                        <p className="text-secondary-600 mt-1">{selectedCategoryData ? `${selectedCategoryData.question_count} spurningar í þessum flokki` : 'Allt bóklega ökuprófið'}</p>
                        {selectedCategoryData && <p className="text-sm text-secondary-500 mt-2">{selectedCategoryData.focus}</p>}
                      </div>
                      <div className="flex items-center gap-4 text-sm text-secondary-500">
                        <span>50 spurningar</span>
                        <span>•</span>
                        <span>{examDuration} mínútur</span>
                      </div>
                    </div>
                  </div>

                  <div className="p-6">
                    {selectedCategoryData && selectedCategoryProgress && (
                      <div className="mb-6">
                        <h3 className="font-medium text-secondary-900 mb-3">Framvinda þín í þessum flokki</h3>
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
                            <h4 className="font-medium text-secondary-900">Innskráning nauðsynleg</h4>
                            <p className="text-sm text-secondary-600">Þú þarft að vera innskráð(ur) til að vista niðurstöður og fylgjast með framvindu.</p>
                          </div>
                        </div>
                        <div className="mt-3 flex gap-2">
                          <button type="button" onClick={() => dispatch(openModal('login'))} className="btn-primary text-sm flex-1">Skrá inn</button>
                          <button type="button" onClick={() => dispatch(openModal('register'))} className="btn-outline text-sm flex-1">Nýskráning</button>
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
                          Hef próf…
                        </span>
                      ) : (
                        'Hefja æfingapróf (50 spurningar)'
                      )}
                    </button>

                    <p className="text-center text-sm text-secondary-500 mt-4">
                      Tímasett próf • Engar skýringar á meðan • Niðurstöður og yfirferð á eftir
                    </p>
                  </div>
                </>
              ) : (
                <div className="flex items-center justify-center h-96">
                  <div className="text-center">
                    <svg className="w-16 h-16 text-secondary-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    <h3 className="text-lg font-medium text-secondary-900 mb-2">Veldu flokk</h3>
                    <p className="text-secondary-500">Veldu flokk eða „Allir flokkar“ til að hefja prófið</p>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Exam Tips */}
        <div className="mt-12">
          <h2 className="text-2xl font-bold text-secondary-900 mb-6 text-center">Góð ráð fyrir prófið</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {[
              {
                title: 'Lærðu umferðarmerkin',
                description: 'Umferðarmerki eru stór hluti prófsins. Farðu vel yfir alla flokka merkja.',
              },
              {
                title: 'Æfðu tímasett próf',
                description: 'Taktu æfingapróf til að venjast tímapressunni og byggja upp öryggi.',
              },
              {
                title: 'Einbeittu þér að veiku blettunum',
                description: 'Skoðaðu framvinduna til að sjá í hvaða flokkum þú þarft meiri æfingu.',
              },
              {
                title: 'Lestu vandlega',
                description: 'Spurningarnar geta falið smáatriði. Lestu hverja spurningu tvisvar áður en þú svarar.',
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