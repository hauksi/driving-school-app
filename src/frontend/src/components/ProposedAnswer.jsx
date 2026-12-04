import React from 'react'

// For questions made from a multiple-choice question: the suggested answer the
// learner judges right or wrong.
const ProposedAnswer = ({ answer, className = '' }) => {
  if (!answer) return null
  return (
    <div className={`rounded-xl border border-primary-200 bg-primary-50 px-4 py-3 ${className}`}>
      <p className="text-xs uppercase tracking-wide text-primary-700">Svar</p>
      <p className="text-lg font-medium text-secondary-900">{answer}</p>
    </div>
  )
}

export default ProposedAnswer
