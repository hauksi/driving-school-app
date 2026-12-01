import { openDB } from 'idb'

const DB_NAME = 'driving-theory-db'
const DB_VERSION = 1

// Store names
const STORES = {
  QUESTIONS: 'questions',
  CATEGORIES: 'categories',
  ROAD_SIGNS: 'roadSigns',
  PROGRESS: 'progress',
  TEST_SESSIONS: 'testSessions',
  ATTEMPTS: 'attempts',
  USER: 'user',
  SETTINGS: 'settings',
}

// Initialize database
export const initDB = async () => {
  return openDB(DB_NAME, DB_VERSION, {
    upgrade(db) {
      // Questions store
      if (!db.objectStoreNames.contains(STORES.QUESTIONS)) {
        const questionsStore = db.createObjectStore(STORES.QUESTIONS, { keyPath: 'id' })
        questionsStore.createIndex('category', 'category_id')
        questionsStore.createIndex('difficulty', 'difficulty')
      }

      // Categories store
      if (!db.objectStoreNames.contains(STORES.CATEGORIES)) {
        db.createObjectStore(STORES.CATEGORIES, { keyPath: 'id' })
      }

      // Road signs store
      if (!db.objectStoreNames.contains(STORES.ROAD_SIGNS)) {
        const signsStore = db.createObjectStore(STORES.ROAD_SIGNS, { keyPath: 'id' })
        signsStore.createIndex('series', 'series')
        signsStore.createIndex('code', 'code', { unique: true })
      }

      // Progress store
      if (!db.objectStoreNames.contains(STORES.PROGRESS)) {
        const progressStore = db.createObjectStore(STORES.PROGRESS, { keyPath: 'id' })
        progressStore.createIndex('user_category', ['user_id', 'category_id'], { unique: true })
      }

      // Test sessions store
      if (!db.objectStoreNames.contains(STORES.TEST_SESSIONS)) {
        const sessionsStore = db.createObjectStore(STORES.TEST_SESSIONS, { keyPath: 'id' })
        sessionsStore.createIndex('user', 'user_id')
      }

      // Attempts store
      if (!db.objectStoreNames.contains(STORES.ATTEMPTS)) {
        const attemptsStore = db.createObjectStore(STORES.ATTEMPTS, { keyPath: 'id', autoIncrement: true })
        attemptsStore.createIndex('user', 'user_id')
        attemptsStore.createIndex('session', 'session_id')
        attemptsStore.createIndex('question', 'question_id')
        attemptsStore.createIndex('timestamp', 'timestamp')
      }

      // User store
      if (!db.objectStoreNames.contains(STORES.USER)) {
        db.createObjectStore(STORES.USER, { keyPath: 'id' })
      }

      // Settings store
      if (!db.objectStoreNames.contains(STORES.SETTINGS)) {
        db.createObjectStore(STORES.SETTINGS, { keyPath: 'key' })
      }
    },
  })
}

// Generic CRUD operations
export const dbGet = async (storeName, key) => {
  const db = await initDB()
  return db.get(storeName, key)
}

export const dbGetAll = async (storeName) => {
  const db = await initDB()
  return db.getAll(storeName)
}

export const dbGetAllFromIndex = async (storeName, indexName, key) => {
  const db = await initDB()
  return db.getAllFromIndex(storeName, indexName, key)
}

export const dbPut = async (storeName, value) => {
  const db = await initDB()
  return db.put(storeName, value)
}

export const dbPutAll = async (storeName, values) => {
  const db = await initDB()
  const tx = db.transaction(storeName, 'readwrite')
  await Promise.all(values.map((v) => tx.store.put(v)))
  return tx.done
}

export const dbDelete = async (storeName, key) => {
  const db = await initDB()
  return db.delete(storeName, key)
}

export const dbClear = async (storeName) => {
  const db = await initDB()
  return db.clear(storeName)
}

export const dbCount = async (storeName) => {
  const db = await initDB()
  return db.count(storeName)
}

// Specific operations for questions
export const cacheQuestions = async (questions) => {
  return dbPutAll(STORES.QUESTIONS, questions)
}

export const getCachedQuestions = async (categoryId = null, difficulty = null) => {
  const db = await initDB()
  let questions = await db.getAll(STORES.QUESTIONS)
  
  if (categoryId) {
    questions = questions.filter((q) => q.category_id === categoryId)
  }
  if (difficulty) {
    questions = questions.filter((q) => q.difficulty === difficulty)
  }
  return questions
}

export const getCachedQuestion = async (questionId) => {
  return dbGet(STORES.QUESTIONS, questionId)
}

// Specific operations for categories
export const cacheCategories = async (categories) => {
  return dbPutAll(STORES.CATEGORIES, categories)
}

export const getCachedCategories = async () => {
  return dbGetAll(STORES.CATEGORIES)
}

// Specific operations for road signs
export const cacheRoadSigns = async (signs) => {
  return dbPutAll(STORES.ROAD_SIGNS, signs)
}

export const getCachedRoadSigns = async (series = null, search = null) => {
  const db = await initDB()
  let signs = await db.getAll(STORES.ROAD_SIGNS)
  
  if (series) {
    signs = signs.filter((s) => s.series === series)
  }
  if (search) {
    const searchLower = search.toLowerCase()
    signs = signs.filter(
      (s) =>
        s.name_icelandic.toLowerCase().includes(searchLower) ||
        s.name_en.toLowerCase().includes(searchLower) ||
        s.description.toLowerCase().includes(searchLower) ||
        s.code.toLowerCase().includes(searchLower)
    )
  }
  return signs
}

export const getCachedRoadSignSeries = async () => {
  const db = await initDB()
  const signs = await db.getAll(STORES.ROAD_SIGNS)
  const seriesMap = {}
  signs.forEach((sign) => {
    if (!seriesMap[sign.series]) {
      seriesMap[sign.series] = { code: sign.series, count: 0 }
    }
    seriesMap[sign.series].count++
  })
  return Object.values(seriesMap)
}

// Specific operations for progress
export const cacheProgress = async (progress) => {
  return dbPutAll(STORES.PROGRESS, progress)
}

export const getCachedProgress = async (userId) => {
  const db = await initDB()
  const allProgress = await db.getAll(STORES.PROGRESS)
  return allProgress.filter((p) => p.user_id === userId)
}

export const getCachedCategoryProgress = async (userId, categoryId) => {
  const db = await initDB()
  return db.getFromIndex(STORES.PROGRESS, 'user_category', [userId, categoryId])
}

// Specific operations for test sessions
export const cacheTestSession = async (session) => {
  return dbPut(STORES.TEST_SESSIONS, session)
}

export const getCachedTestSessions = async (userId) => {
  const db = await initDB()
  const allSessions = await db.getAll(STORES.TEST_SESSIONS)
  return allSessions.filter((s) => s.user_id === userId)
}

export const getCachedTestSession = async (sessionId) => {
  return dbGet(STORES.TEST_SESSIONS, sessionId)
}

// Specific operations for attempts
export const cacheAttempt = async (attempt) => {
  return dbPut(STORES.ATTEMPTS, attempt)
}

export const cacheAttempts = async (attempts) => {
  return dbPutAll(STORES.ATTEMPTS, attempts)
}

export const getCachedAttempts = async (userId, sessionId = null) => {
  const db = await initDB()
  let attempts = await db.getAllFromIndex(STORES.ATTEMPTS, 'user', userId)
  
  if (sessionId) {
    attempts = attempts.filter((a) => a.session_id === sessionId)
  }
  
  return attempts.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp))
}

// Specific operations for user
export const cacheUser = async (user) => {
  return dbPut(STORES.USER, user)
}

export const getCachedUser = async () => {
  const db = await initDB()
  return db.getAll(STORES.USER)
}

export const clearCachedUser = async () => {
  return dbClear(STORES.USER)
}

// Specific operations for settings
export const setSetting = async (key, value) => {
  return dbPut(STORES.SETTINGS, { key, value })
}

export const getSetting = async (key, defaultValue = null) => {
  const db = await initDB()
  const result = await db.get(STORES.SETTINGS, key)
  return result ? result.value : defaultValue
}

// Clear all data
export const clearAllData = async () => {
  const db = await initDB()
  const tx = db.transaction(Object.values(STORES), 'readwrite')
  await Promise.all(Object.values(STORES).map((store) => tx.objectStore(store).clear()))
  return tx.done
}

// Sync status
export const getSyncStatus = async () => {
  const db = await initDB()
  const pendingAttempts = await db.getAllFromIndex(STORES.ATTEMPTS, 'user', 0) // placeholder
  return {
    pendingAttempts: pendingAttempts.length,
    lastSync: await getSetting('lastSync'),
  }
}

export const setLastSync = async (timestamp = Date.now()) => {
  return setSetting('lastSync', timestamp)
}