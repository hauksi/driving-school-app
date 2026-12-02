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
      return rejectWithValue(error.response?.data?.detail || 'Ekki tókst að sækja gögn')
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
      return rejectWithValue(error.response?.data?.detail || 'Ekki tókst að sækja gögn')
    }
  }
)

export const fetchRandomQuestions = createAsyncThunk(
  'questions/fetchRandomQuestions',
  async ({ category, count = 10, difficulty }, { rejectWithValue, getState }) => {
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
      // The API returns a page in database order; shuffle it so each quiz
      // differs, and attach the (Icelandic) category name, which the API
      // does not include, for the quiz badge and the per-category results.
      const names = Object.fromEntries(
        (getState().questions.categories || []).map((c) => [c.id, c.name_icelandic])
      )
      const questions = [...response.data.questions]
      for (let i = questions.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1))
        ;[questions[i], questions[j]] = [questions[j], questions[i]]
      }
      return {
        ...response.data,
        questions: questions.map((q) => ({ ...q, category: q.category || names[q.category_id] })),
      }
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Ekki tókst að sækja gögn')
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
      return rejectWithValue(error.response?.data?.detail || 'Ekki tókst að sækja gögn')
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