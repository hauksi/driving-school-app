import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import api from '../../api/client'

// Async thunks
export const fetchOverallProgress = createAsyncThunk(
  'progress/fetchOverallProgress',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/progress')
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch progress')
    }
  }
)

export const fetchCategoryProgress = createAsyncThunk(
  'progress/fetchCategoryProgress',
  async (categoryId, { rejectWithValue }) => {
    try {
      const response = await api.get(`/progress/category/${categoryId}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch category progress')
    }
  }
)

export const fetchUserAttempts = createAsyncThunk(
  'progress/fetchUserAttempts',
  async ({ sessionId, limit = 50 }, { rejectWithValue }) => {
    try {
      const params = new URLSearchParams()
      if (sessionId) params.append('session_id', sessionId)
      params.append('limit', limit)
      const response = await api.get(`/attempts?${params.toString()}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch attempts')
    }
  }
)

const initialState = {
  overall: null,
  categories: {},
  attempts: [],
  isLoading: false,
  error: null,
}

const progressSlice = createSlice({
  name: 'progress',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null
    },
    clearAttempts: (state) => {
      state.attempts = []
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch overall progress
      .addCase(fetchOverallProgress.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchOverallProgress.fulfilled, (state, action) => {
        state.isLoading = false
        state.overall = action.payload
        // Update categories map
        if (action.payload.categories) {
          action.payload.categories.forEach((cat) => {
            state.categories[cat.category_id] = cat
          })
        }
      })
      .addCase(fetchOverallProgress.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch category progress
      .addCase(fetchCategoryProgress.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchCategoryProgress.fulfilled, (state, action) => {
        state.isLoading = false
        state.categories[action.payload.category_id] = action.payload
      })
      .addCase(fetchCategoryProgress.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch user attempts
      .addCase(fetchUserAttempts.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchUserAttempts.fulfilled, (state, action) => {
        state.isLoading = false
        state.attempts = action.payload
      })
      .addCase(fetchUserAttempts.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
  },
})

export const { clearError, clearAttempts } = progressSlice.actions
export default progressSlice.reducer