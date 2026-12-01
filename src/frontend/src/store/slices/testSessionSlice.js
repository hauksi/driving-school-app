import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import api from '../../api/client'

// Async thunks
export const createTestSession = createAsyncThunk(
  'testSession/createTestSession',
  async ({ categoryId, language = 'en' }, { rejectWithValue }) => {
    try {
      const response = await api.post('/test-sessions', { category_id: categoryId, language })
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to create test session')
    }
  }
)

export const fetchTestSession = createAsyncThunk(
  'testSession/fetchTestSession',
  async (sessionId, { rejectWithValue }) => {
    try {
      const response = await api.get(`/test-sessions/${sessionId}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch test session')
    }
  }
)

export const fetchUserTestSessions = createAsyncThunk(
  'testSession/fetchUserTestSessions',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/test-sessions')
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch test sessions')
    }
  }
)

export const updateTestSession = createAsyncThunk(
  'testSession/updateTestSession',
  async ({ sessionId, data }, { rejectWithValue }) => {
    try {
      const response = await api.put(`/test-sessions/${sessionId}`, data)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to update test session')
    }
  }
)

export const submitAnswer = createAsyncThunk(
  'testSession/submitAnswer',
  async ({ questionId, answer, sessionId }, { rejectWithValue }) => {
    try {
      const response = await api.post('/attempts', { question_id: questionId, answer, session_id: sessionId })
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to submit answer')
    }
  }
)

const initialState = {
  session: null,
  sessions: [],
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
      // Fetch test session
      .addCase(fetchTestSession.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchTestSession.fulfilled, (state, action) => {
        state.isLoading = false
        state.session = action.payload
      })
      .addCase(fetchTestSession.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch user test sessions
      .addCase(fetchUserTestSessions.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchUserTestSessions.fulfilled, (state, action) => {
        state.isLoading = false
        state.sessions = action.payload
      })
      .addCase(fetchUserTestSessions.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Update test session
      .addCase(updateTestSession.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(updateTestSession.fulfilled, (state, action) => {
        state.isLoading = false
        state.session = action.payload
      })
      .addCase(updateTestSession.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Submit answer
      .addCase(submitAnswer.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(submitAnswer.fulfilled, (state, _action) => {
        state.isLoading = false
        // The response contains the answer feedback
        // The session will be updated separately if needed
      })
      .addCase(submitAnswer.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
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