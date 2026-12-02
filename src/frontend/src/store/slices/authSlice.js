import { createSlice, createAsyncThunk } from '@reduxjs/toolkit'
import api from '../../api/client'

// Turn API error details into a message the user can read (in Icelandic).
// FastAPI validation errors arrive as an array of objects, which cannot be
// rendered directly, so they are mapped to a generic message too.
const AUTH_ERRORS = {
  'Incorrect email or password': 'Rangt netfang eða lykilorð',
  'Email already registered': 'Netfangið er þegar skráð',
  'Inactive user': 'Aðgangurinn er óvirkur',
  'Could not validate credentials': 'Innskráning rann út, skráðu þig inn aftur',
}

const authErrorMessage = (error, fallback) => {
  if (!error.response) return 'Ekki náðist samband við þjóninn'
  const detail = error.response.data?.detail
  if (Array.isArray(detail)) {
    const fields = detail.map((d) => d?.loc?.[d.loc.length - 1])
    if (fields.includes('email')) return 'Ógilt netfang'
    if (fields.includes('password')) return 'Ógilt lykilorð'
    return fallback
  }
  if (typeof detail === 'string') return AUTH_ERRORS[detail] || detail
  return fallback
}

// Async thunks
export const loginUser = createAsyncThunk(
  'auth/login',
  async ({ email, password }, { rejectWithValue }) => {
    try {
      const response = await api.post('/auth/login', { email, password })
      return response.data
    } catch (error) {
      return rejectWithValue(authErrorMessage(error, 'Innskráning mistókst'))
    }
  }
)

export const registerUser = createAsyncThunk(
  'auth/register',
  async ({ email, password }, { rejectWithValue }) => {
    try {
      // /auth/register only creates the account (no token), so sign straight
      // in afterwards; otherwise the new user stayed logged out.
      await api.post('/auth/register', { email, password })
      const response = await api.post('/auth/login', { email, password })
      return response.data
    } catch (error) {
      return rejectWithValue(authErrorMessage(error, 'Nýskráning mistókst'))
    }
  }
)

export const fetchCurrentUser = createAsyncThunk(
  'auth/fetchCurrentUser',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/auth/me')
      return response.data
    } catch (error) {
      return rejectWithValue(error.response?.data?.detail || 'Ekki tókst að sækja gögn')
    }
  }
)

const initialState = {
  user: null,
  token: localStorage.getItem('access_token'),
  isAuthenticated: false,
  // `initialized` flips to true once the initial auth hydration attempt has
  // finished (either a token was validated, or we know there is no token).
  // Protected routes must wait for this before deciding to redirect.
  initialized: false,
  isLoading: false,
  error: null,
}

const authSlice = createSlice({
  name: 'auth',
  initialState,
  reducers: {
    logout: (state) => {
      state.user = null
      state.token = null
      state.isAuthenticated = false
      state.initialized = true
      localStorage.removeItem('access_token')
    },
    setInitialized: (state) => {
      state.initialized = true
    },
    clearError: (state) => {
      state.error = null
    },
    setToken: (state, action) => {
      state.token = action.payload
      state.isAuthenticated = !!action.payload
      if (action.payload) {
        localStorage.setItem('access_token', action.payload)
      } else {
        localStorage.removeItem('access_token')
      }
    },
  },
  extraReducers: (builder) => {
    builder
      // Login
      .addCase(loginUser.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(loginUser.fulfilled, (state, action) => {
        state.isLoading = false
        state.user = action.payload.user
        state.token = action.payload.access_token
        state.isAuthenticated = true
        state.initialized = true
        localStorage.setItem('access_token', action.payload.access_token)
      })
      .addCase(loginUser.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Register
      .addCase(registerUser.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(registerUser.fulfilled, (state, action) => {
        state.isLoading = false
        state.user = action.payload.user
        state.token = action.payload.access_token
        state.isAuthenticated = true
        state.initialized = true
        localStorage.setItem('access_token', action.payload.access_token)
      })
      .addCase(registerUser.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload
      })
      // Fetch current user
      .addCase(fetchCurrentUser.pending, (state) => {
        state.isLoading = true
      })
      .addCase(fetchCurrentUser.fulfilled, (state, action) => {
        state.isLoading = false
        state.user = action.payload
        state.isAuthenticated = true
        state.initialized = true
      })
      .addCase(fetchCurrentUser.rejected, (state, _action) => {
        state.isLoading = false
        state.user = null
        state.token = null
        state.isAuthenticated = false
        state.initialized = true
        localStorage.removeItem('access_token')
      })
  },
})

export const { logout, clearError, setToken, setInitialized } = authSlice.actions
export default authSlice.reducer