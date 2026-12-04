// Practice progress, kept in this browser's localStorage. There are no user
// accounts, so every visitor (every browser) has their own progress.

const KEY = 'okuprof_progress_v1'
const MAX_ATTEMPTS = 200

const empty = () => ({ categories: {}, attempts: [], currentStreak: 0, bestStreak: 0 })

const load = () => {
  try {
    return { ...empty(), ...JSON.parse(localStorage.getItem(KEY)) }
  } catch {
    return empty()
  }
}

const save = (data) => {
  try {
    localStorage.setItem(KEY, JSON.stringify(data))
  } catch (error) {
    // Storage can be full or blocked; practising still works, it just isn't saved.
    console.warn('Could not save progress:', error)
  }
}

export const recordAttempt = (question, answer) => {
  const data = load()
  const isCorrect = answer === question.answer
  const timestamp = new Date().toISOString()

  const category = data.categories[question.category_id] || {
    category_id: question.category_id,
    questions_answered: 0,
    questions_correct: 0,
    streak: 0,
  }
  category.questions_answered += 1
  category.questions_correct += isCorrect ? 1 : 0
  category.streak = isCorrect ? category.streak + 1 : 0
  category.last_answered_at = timestamp
  data.categories[question.category_id] = category

  data.currentStreak = isCorrect ? data.currentStreak + 1 : 0
  data.bestStreak = Math.max(data.bestStreak, data.currentStreak)

  data.attempts.unshift({
    id: `${Date.now()}-${question.id}`,
    is_correct: isCorrect,
    timestamp,
    question: { question: question.question, category: question.category },
  })
  data.attempts = data.attempts.slice(0, MAX_ATTEMPTS)
  save(data)

  return { is_correct: isCorrect, correct_answer: question.answer, explanation: question.explanation }
}

export const getOverallProgress = () => {
  const data = load()
  const categories = Object.values(data.categories)
  const answered = categories.reduce((sum, c) => sum + c.questions_answered, 0)
  const correct = categories.reduce((sum, c) => sum + c.questions_correct, 0)
  return {
    total_questions_answered: answered,
    total_questions_correct: correct,
    overall_accuracy: answered ? Math.round((correct / answered) * 10000) / 100 : 0,
    categories,
    current_streak: data.currentStreak,
    best_streak: data.bestStreak,
  }
}

export const getAttempts = (limit = 50) => load().attempts.slice(0, limit)
