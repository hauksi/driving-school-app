import React, { useState } from 'react'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { loginUser, registerUser, fetchCurrentUser } from '../store/slices/authSlice'
import { closeAllModals } from '../store/slices/uiSlice'

const AuthModal = ({ mode, onSwitchMode }) => {
  const dispatch = useAppDispatch()
  const { isLoading, error } = useAppSelector((state) => state.auth)
  const [formData, setFormData] = useState({ email: '', password: '', confirmPassword: '' })
  const [localError, setLocalError] = useState('')

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
    setLocalError('')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLocalError('')

    if (mode === 'register') {
      if (formData.password !== formData.confirmPassword) {
        setLocalError('Lykilorðin stemma ekki')
        return
      }
      if (formData.password.length < 8) {
        setLocalError('Lykilorð þarf að vera minnst 8 stafir')
        return
      }
    }

    try {
      if (mode === 'login') {
        await dispatch(loginUser({ email: formData.email, password: formData.password })).unwrap()
      } else {
        await dispatch(registerUser({ email: formData.email, password: formData.password })).unwrap()
      }
      dispatch(fetchCurrentUser())
      // Stay on the current page (e.g. Practice) so the user can carry on.
      dispatch(closeAllModals())
    } catch (err) {
      setLocalError(err || 'Innskráning mistókst')
    }
  }

  return (
    <div
      className="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50 animate-fade-in"
      onClick={(e) => { if (e.target === e.currentTarget) dispatch(closeAllModals()) }}
      onKeyDown={(e) => { if (e.key === 'Escape') dispatch(closeAllModals()) }}
      role="dialog"
      aria-modal="true"
    >
      <div className="bg-white rounded-xl shadow-xl w-full max-w-md animate-slide-up">
        <div className="p-6">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-2xl font-bold text-secondary-900">
              {mode === 'login' ? 'Velkomin aftur' : 'Stofna aðgang'}
            </h2>
            <button
              type="button"
              onClick={() => dispatch(closeAllModals())}
              className="p-2 rounded-lg hover:bg-secondary-100"
              aria-label="Loka"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>

          {(error || localError) && (
            <div className="mb-4 p-3 bg-danger-50 border border-danger-200 rounded-lg text-danger-700 text-sm">
              {localError || error}
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label htmlFor="email" className="label">Netfang</label>
              <input
                id="email"
                name="email"
                type="email"
                value={formData.email}
                onChange={handleChange}
                className="input"
                placeholder="netfang@daemi.is"
                required
                autoComplete="email"
                disabled={isLoading}
              />
            </div>

            <div>
              <label htmlFor="password" className="label">Lykilorð</label>
              <input
                id="password"
                name="password"
                type="password"
                value={formData.password}
                onChange={handleChange}
                className="input"
                placeholder="••••••••"
                required
                autoComplete={mode === 'login' ? 'current-password' : 'new-password'}
                disabled={isLoading}
              />
            </div>

            {mode === 'register' && (
              <div>
                <label htmlFor="confirmPassword" className="label">Staðfesta lykilorð</label>
                <input
                  id="confirmPassword"
                  name="confirmPassword"
                  type="password"
                  value={formData.confirmPassword}
                  onChange={handleChange}
                  className="input"
                  placeholder="••••••••"
                  required
                  autoComplete="new-password"
                  disabled={isLoading}
                />
              </div>
            )}

            <button
              type="submit"
              disabled={isLoading}
              className="btn-primary w-full py-3"
            >
              {isLoading ? (
                <span className="flex items-center justify-center gap-2">
                  <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                  </svg>
                  {mode === 'login' ? 'Skrái inn…' : 'Stofna aðgang…'}
                </span>
              ) : (
                mode === 'login' ? 'Skrá inn' : 'Stofna aðgang'
              )}
            </button>
          </form>

          <p className="mt-6 text-center text-secondary-600 text-sm">
            {mode === 'login' ? 'Ertu ekki með aðgang?' : 'Ertu nú þegar með aðgang?'}
            <button
              onClick={onSwitchMode}
              className="ml-2 text-primary-600 hover:text-primary-700 font-medium"
            >
              {mode === 'login' ? 'Nýskráning' : 'Skrá inn'}
            </button>
          </p>
        </div>
      </div>
    </div>
  )
}

export default AuthModal