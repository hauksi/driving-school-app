import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import { recordAttempt } from '../../utils/progressStore'

// Async thunks. Sessions only live in memory; answers are saved to the
// browser's progress store.
export const createTestSession = createAsyncThunk(
  'testSession/createTestSession',
  async ({ categoryId }) => ({ id: Date.now(), category_id: categoryId })
)

export const updateTestSession = createAsyncThunk(
  'testSession/updateTestSession',
  async ({ data }) => data
)

export const submitAnswer = createAsyncThunk(
  'testSession/submitAnswer',
  async ({ question, answer }) => recordAttempt(question, answer)
)

const initialState = {
  session: null,
  currentQuestionIndex: 0,
  // Answers are keyed by question id ({ [questionId]: boolean }) so scoring is
  // independent of the order questions are answered in (exam navigator allows
  // out-of-order navigation).
  answers: {},
  timer: {
    duration: 0, // in seconds
    remaining: 0,
    isRunning: false,
  },
  isLoading: false,
  error: null,
}

const testSessionSlice = createSlice({
  name: 'testSession',
  initialState,
  reducers: {
    setSession: (state, action) => {
      state.session = action.payload
      state.currentQuestionIndex = 0
      state.answers = {}
      if (action.payload.timer_duration) {
        state.timer.duration = action.payload.timer_duration
        state.timer.remaining = action.payload.timer_duration
      }
    },
    clearSession: (state) => {
      state.session = null
      state.currentQuestionIndex = 0
      state.answers = {}
      state.timer = { duration: 0, remaining: 0, isRunning: false }
    },
    setCurrentQuestionIndex: (state, action) => {
      state.currentQuestionIndex = action.payload
    },
    addAnswer: (state, action) => {
      state.answers[action.payload.questionId] = action.payload.answer
    },
    setAnswers: (state, action) => {
      state.answers = action.payload
    },
    startTimer: (state) => {
      state.timer.isRunning = true
    },
    pauseTimer: (state) => {
      state.timer.isRunning = false
    },
    tickTimer: (state) => {
      if (state.timer.remaining > 0) {
        state.timer.remaining -= 1
      }
    },
    resetTimer: (state) => {
      state.timer.remaining = state.timer.duration
      state.timer.isRunning = false
    },
    setTimerDuration: (state, action) => {
      state.timer.duration = action.payload
      state.timer.remaining = action.payload
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      // Create test session
      .addCase(createTestSession.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(createTestSession.fulfilled, (state, action) => {
        state.isLoading = false
        state.session = action.payload
        state.currentQuestionIndex = 0
        state.answers = {}
        // Default to 30 minutes for exam mode (override with setTimerDuration).
        state.timer.duration = 30 * 60
        state.timer.remaining = 30 * 60
      })
      .addCase(createTestSession.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Update test session (keep the questions attached to the session)
      .addCase(updateTestSession.fulfilled, (state, action) => {
        if (state.session) Object.assign(state.session, action.payload)
      })
  },
})

export const {
  setSession,
  clearSession,
  setCurrentQuestionIndex,
  addAnswer,
  setAnswers,
  startTimer,
  pauseTimer,
  tickTimer,
  resetTimer,
  setTimerDuration,
  clearError,
} = testSessionSlice.actions
export default testSessionSlice.reducer