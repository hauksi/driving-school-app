import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import api from '../../api/client'

// Async thunks
export const fetchRoadSigns = createAsyncThunk(
  'roadSigns/fetchRoadSigns',
  async ({ series, code, search, page = 1, page_size = 50 }, { rejectWithValue }) => {
    try {
      const params = new URLSearchParams()
      if (series) params.append('series', series)
      if (code) params.append('code', code)
      if (search) params.append('search', search)
      params.append('page', page)
      params.append('page_size', page_size)
      const response = await api.get(`/road-signs?${params.toString()}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch road signs')
    }
  }
)

export const fetchRoadSignSeries = createAsyncThunk(
  'roadSigns/fetchRoadSignSeries',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/road-signs/series')
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch road sign series')
    }
  }
)

export const fetchRoadSign = createAsyncThunk(
  'roadSigns/fetchRoadSign',
  async (signId, { rejectWithValue }) => {
    try {
      const response = await api.get(`/road-signs/${signId}`)
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch road sign')
    }
  }
)

const initialState = {
  signs: [],
  series: [],
  currentSign: null,
  pagination: {
    total: 0,
    page: 1,
    page_size: 50,
  },
  filters: {
    series: '',
    code: '',
    search: '',
  },
  isLoading: false,
  error: null,
}

const roadSignsSlice = createSlice({
  name: 'roadSigns',
  initialState,
  reducers: {
    setFilters: (state, action) => {
      state.filters = { ...state.filters, ...action.payload }
    },
    clearFilters: (state) => {
      state.filters = { series: '', code: '', search: '' }
    },
    clearCurrentSign: (state) => {
      state.currentSign = null
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch road signs
      .addCase(fetchRoadSigns.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchRoadSigns.fulfilled, (state, action) => {
        state.isLoading = false
        state.signs = action.payload.signs
        state.pagination = {
          total: action.payload.total,
          page: action.payload.page,
          page_size: action.payload.page_size,
        }
      })
      .addCase(fetchRoadSigns.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch road sign series
      .addCase(fetchRoadSignSeries.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchRoadSignSeries.fulfilled, (state, action) => {
        state.isLoading = false
        state.series = action.payload
      })
      .addCase(fetchRoadSignSeries.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch single road sign
      .addCase(fetchRoadSign.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchRoadSign.fulfilled, (state, action) => {
        state.isLoading = false
        state.currentSign = action.payload
      })
      .addCase(fetchRoadSign.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
  },
})

export const { setFilters, clearFilters, clearCurrentSign, clearError } = roadSignsSlice.actions
export default roadSignsSlice.reducer