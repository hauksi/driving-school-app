import React, { useState } from 'react'

/**
 * Renders the illustration for a question.
 *
 * `imageRef` is a sign code; the picture is `public/signs/<code>.jpg` (see
 * src/scripts/fetch_sign_images.py). If the file is missing we fall back to a
 * label card so the question stays answerable.
 */
const QuestionImage = ({ imageRef, alt = 'Mynd með spurningu' }) => {
  // Remember which picture failed, so the next question gets its own attempt.
  const [failedRef, setFailedRef] = useState(null)

  if (!imageRef || imageRef === 'N/A') return null

  if (failedRef !== imageRef) {
    return (
      <div className="mb-6">
        <img
          src={`/signs/${imageRef}.jpg`}
          alt={alt}
          className="question-image mx-auto h-40 w-auto object-contain"
          onError={() => setFailedRef(imageRef)}
        />
      </div>
    )
  }

  return (
    <div className="mb-6">
      <div className="mx-auto max-w-md rounded-xl border border-secondary-200 bg-white p-4 text-center">
        <div className="mx-auto mb-3 inline-flex h-16 min-w-16 items-center justify-center rounded-full bg-primary-50 px-3 font-bold text-primary-700">
          {imageRef}
        </div>
        <p className="text-xs uppercase tracking-wide text-secondary-500">Umferðarmerki</p>
      </div>
    </div>
  )
}

export default QuestionImage
