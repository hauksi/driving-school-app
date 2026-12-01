import React, { useState } from 'react'

// Human-readable labels for non-sign reference diagrams. These are scenario
// images (there is no single traffic sign to name), so we describe the scene.
const REFERENCE_LABELS = {
  logregla_engin_merki: 'Traffic control — police officer directing traffic (no signs)',
  Kross_engin_merki: 'Unmarked intersection (no signs)',
}

// `image_ref` looks like "204_Stöðvunarskylda" (code + Icelandic name) or a
// bare slug like "logregla_engin_merki". Split off the leading sign code.
const parseRef = (ref) => {
  const idx = ref.indexOf('_')
  if (idx === -1) return { code: '', name: ref.replace(/_/g, ' ') }
  return { code: ref.slice(0, idx), name: ref.slice(idx + 1).replace(/_/g, ' ') }
}

/**
 * Renders the illustration for a question.
 *
 * No sign-image assets are bundled with the app, so if the referenced asset is
 * missing (the current situation) we fall back to an Icelandic sign-name/label
 * card. This keeps sign-based questions answerable instead of showing a broken
 * image. If real assets are added later under `public/signs/<image_ref>.png`
 * they are displayed automatically.
 */
const QuestionImage = ({ imageRef, alt = 'Question illustration' }) => {
  const [errored, setErrored] = useState(false)

  if (!imageRef || imageRef === 'N/A') return null

  const parsed = parseRef(imageRef)
  const label = REFERENCE_LABELS[imageRef] || parsed?.name

  if (!errored) {
    return (
      <div className="mb-6">
        <img
          src={`/signs/${imageRef}.png`}
          alt={alt}
          className="question-image mx-auto"
          onError={() => setErrored(true)}
        />
      </div>
    )
  }

  return (
    <div className="mb-6">
      <div className="mx-auto max-w-md rounded-xl border border-secondary-200 bg-white p-4 text-center">
        <div className="mx-auto mb-3 inline-flex h-16 min-w-16 items-center justify-center rounded-full bg-primary-50 px-3 font-bold text-primary-700">
          {parsed?.code || '—'}
        </div>
        <p className="text-xs uppercase tracking-wide text-secondary-500">Road sign reference</p>
        <p className="mt-1 text-lg font-semibold text-secondary-900">{label}</p>
      </div>
    </div>
  )
}

export default QuestionImage
