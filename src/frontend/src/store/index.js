import { configureStore } from '@reduxjs/toolkit'
import questionsSlice from './slices/questionsSlice'
import progressSlice from './slices/progressSlice'
import roadSignsSlice from './slices/roadSignsSlice'
import testSessionSlice from './slices/testSessionSlice'
import uiSlice from './slices/uiSlice'

export const store = configureStore({
  reducer: {
    questions: questionsSlice,
    progress: progressSlice,
    roadSigns: roadSignsSlice,
    testSession: testSessionSlice,
    ui: uiSlice,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['testSession/setSession'],
        ignoredPaths: ['testSession.session'],
      },
    }),
})