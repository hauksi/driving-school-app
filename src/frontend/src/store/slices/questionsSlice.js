import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import api from '../../api/client'

// Async thunks
export const fetchCategories = createAsyncThunk(
  'questions/fetchCategories',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/categories')
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch categories')
    }
  }
)

export const fetchQuestions = createAsyncThunk(
  'questions/fetchQuestions',
  async ({ category, difficulty, page = 1, page_size = 20 }, { rejectWithValue }) => {
    try {
      const params = new URLSearchParams()
      if (category) params.append('category', category)
      if (difficulty) params.append('difficulty', difficulty)
      params.append('page', page)
      params.append('page_size', page_size)
      const response = await api.get(`/questions?${params.toString()}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch questions')
    }
  }
)

export const fetchRandomQuestions = createAsyncThunk(
  'questions/fetchRandomQuestions',
  async ({ category, count = 10, difficulty }, { rejectWithValue }) => {
    try {
      const params = new URLSearchParams()
      if (category) params.append('category', category)
      if (difficulty) params.append('difficulty', difficulty)
      params.append('page_size', count)
      // Get a random page for variety
      const totalResponse = await api.get(`/questions?${params.toString()}`)
      const total = totalResponse.data.total
      if (total === 0) return { questions: [], total: 0 }
      const randomPage = Math.floor(Math.random() * Math.ceil(total / count)) + 1
      params.append('page', randomPage)
      const response = await api.get(`/questions?${params.toString()}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch random questions')
    }
  }
)

export const fetchQuestion = createAsyncThunk(
  'questions/fetchQuestion',
  async (questionId, { rejectWithValue }) => {
    try {
      const response = await api.get(`/questions/${questionId}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch question')
    }
  }
)

const initialState = {
  categories: [],
  questions: [],
  currentQuestion: null,
  pagination: {
    total: 0,
    page: 1,
    page_size: 20,
  },
  isLoading: false,
  error: null,
}

const questionsSlice = createSlice({
  name: 'questions',
  initialState,
  reducers: {
    clearCurrentQuestion: (state) => {
      state.currentQuestion = null
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch categories
      .addCase(fetchCategories.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchCategories.fulfilled, (state, action) => {
        state.isLoading = false
        state.categories = action.payload
      })
      .addCase(fetchCategories.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch questions
      .addCase(fetchQuestions.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchQuestions.fulfilled, (state, action) => {
        state.isLoading = false
        state.questions = action.payload.questions
        state.pagination = {
          total: action.payload.total,
          page: action.payload.page,
          page_size: action.payload.page_size,
        }
      })
      .addCase(fetchQuestions.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch random questions
      .addCase(fetchRandomQuestions.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchRandomQuestions.fulfilled, (state, action) => {
        state.isLoading = false
        state.questions = action.payload.questions
        state.pagination = {
          total: action.payload.total,
          page: action.payload.page,
          page_size: action.payload.page_size,
        }
      })
      .addCase(fetchRandomQuestions.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch single question
      .addCase(fetchQuestion.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchQuestion.fulfilled, (state, action) => {
        state.isLoading = false
        state.currentQuestion = action.payload
      })
      .addCase(fetchQuestion.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
  },
})

export const { clearCurrentQuestion, clearError } = questionsSlice.actions
export default questionsSlice.reducer