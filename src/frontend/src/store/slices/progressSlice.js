import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import { getOverallProgress, getAttempts } from '../../utils/progressStore'

// Async thunks (progress lives in the browser, see utils/progressStore.js)
export const fetchOverallProgress = createAsyncThunk(
  'progress/fetchOverallProgress',
  async () => getOverallProgress()
)

export const fetchUserAttempts = createAsyncThunk(
  'progress/fetchUserAttempts',
  async ({ limit = 50 } = {}) => getAttempts(limit)
)

const initialState = {
  overall: null,
  attempts: [],
  isLoading: false,
}

const progressSlice = createSlice({
  name: 'progress',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchOverallProgress.fulfilled, (state, action) => {
        state.overall = action.payload
      })
      .addCase(fetchUserAttempts.fulfilled, (state, action) => {
        state.attempts = action.payload
      })
  },
})

export default progressSlice.reducer
