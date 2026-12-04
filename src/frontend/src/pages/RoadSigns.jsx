import React, { useEffect, useState } from 'react'
import { useAppSelector, useAppDispatch } from '../hooks/useRedux'
import { fetchRoadSigns, fetchRoadSignSeries, setFilters, clearFilters } from '../store/slices/roadSignsSlice'

// The sign's picture, or its number if there is no picture for it.
const SignImage = ({ sign, className }) => {
  const [failed, setFailed] = useState(false)
  if (failed) return <div className="text-4xl font-bold text-primary-600">{sign.code}</div>
  return (
    <img
      src={`/signs/${sign.code}.jpg`}
      alt={`${sign.code} ${sign.name_icelandic}`}
      loading="lazy"
      className={`${className} w-auto max-w-full object-contain`}
      onError={() => setFailed(true)}
    />
  )
}

const RoadSigns = () => {
  const dispatch = useAppDispatch()
  const { signs, series, pagination, filters, isLoading } = useAppSelector((state) => state.roadSigns)
  const [selectedSeries, setSelectedSeries] = useState('')
  const [searchQuery, setSearchQuery] = useState('')
  const [selectedSign, setSelectedSign] = useState(null)

  useEffect(() => {
    dispatch(fetchRoadSignSeries())
  }, [dispatch])

  // Re-query whenever the search text or series filter changes (debounced so
  // typing doesn't fire a request per keystroke). Previously the filters were
  // stored but never sent to the API, so search and series did nothing.
  useEffect(() => {
    const t = setTimeout(() => {
      dispatch(fetchRoadSigns({ ...filters, page_size: 100 }))
    }, 250)
    return () => clearTimeout(t)
  }, [dispatch, filters])

  const handleSearch = (e) => {
    const value = e.target.value
    setSearchQuery(value)
    dispatch(setFilters({ search: value }))
  }

  const handleSeriesChange = (e) => {
    const value = e.target.value
    setSelectedSeries(value)
    dispatch(setFilters({ series: value || undefined }))
  }

  const handleClearFilters = () => {
    setSelectedSeries('')
    setSearchQuery('')
    dispatch(clearFilters())
  }

  const seriesNames = {
    '100': 'Viðvörunarmerki',
    '200': 'Forgangsmerki',
    '300': 'Bannmerki',
    '400': 'Boðmerki',
    '500': 'Sérreglumerki',
    '600': 'Upplýsingamerki',
    '700': 'Vegvísar og þjónustumerki',
    '800': 'Undirmerki',
    '900': 'Önnur merki',
  }

  return (
    <div className="min-h-screen bg-secondary-50">
      <div className="container-main py-8 lg:py-12">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl lg:text-4xl font-bold text-secondary-900 mb-2">Umferðarmerki</h1>
          <p className="text-secondary-600 text-lg">Öll íslensk umferðarmerki eftir flokkum samkvæmt reglugerð nr. 250/2024. Leitaðu eftir númeri, heiti eða lýsingu.</p>
        </div>

        {/* Filters */}
        <div className="card mb-8">
          <div className="p-4 border-b border-secondary-200">
            <h3 className="font-semibold text-secondary-900">Síur</h3>
          </div>
          <div className="p-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="label">Leit</label>
                <input
                  type="text"
                  value={searchQuery}
                  onChange={handleSearch}
                  placeholder="Leita eftir heiti, númeri eða lýsingu…"
                  className="input"
                />
              </div>
              <div>
                <label className="label">Flokkur</label>
                <select
                  value={selectedSeries}
                  onChange={handleSeriesChange}
                  className="input"
                >
                  <option value="">Allir flokkar</option>
                  {series.map((s) => (
                    <option key={s.code} value={s.code}>
                      {s.code} – {seriesNames[s.code] || s.name}
                    </option>
                  ))}
                </select>
              </div>
              <div className="flex items-end">
                <button
                  onClick={handleClearFilters}
                  disabled={!selectedSeries && !searchQuery}
                  className="btn-secondary w-full"
                >
                  Hreinsa síur
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Results Count */}
        <div className="mb-4 flex items-center justify-between">
          <p className="text-secondary-600">
            Sýni {signs.length} af {pagination.total} merkjum
          </p>
          {selectedSeries && (
            <span className="badge badge-primary">
              {selectedSeries} – {seriesNames[selectedSeries]}
            </span>
          )}
        </div>

        {/* Sign Grid */}
        {isLoading ? (
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
            {[...Array(10)].map((_, i) => (
              <div key={i} className="road-sign-card animate-pulse">
                <div className="w-full h-32 bg-secondary-200 rounded-lg mb-3" />
                <div className="h-4 bg-secondary-200 rounded w-3/4 mx-auto mb-2" />
                <div className="h-3 bg-secondary-200 rounded w-1/2 mx-auto" />
              </div>
            ))}
          </div>
        ) : signs.length > 0 ? (
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4 mb-8">
            {signs.map((sign) => (
              <button
                key={sign.id}
                onClick={() => setSelectedSign(sign)}
                className="road-sign-card"
              >
                <div className="relative w-full h-32 bg-secondary-50 rounded-lg flex items-center justify-center mb-3 overflow-hidden">
                  <SignImage sign={sign} className="h-28" />
                </div>
                <h4 className="font-medium text-secondary-900 text-sm mb-1 truncate">
                  {sign.name_icelandic}
                </h4>
                <div className="mt-2 flex items-center justify-center gap-2">
                  <span className="badge badge-secondary text-xs">{sign.code}</span>
                  <span className="badge badge-primary text-xs">{sign.shape}</span>
                </div>
              </button>
            ))}
          </div>
        ) : (
          <div className="text-center py-12">
            <svg className="w-16 h-16 text-secondary-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <h3 className="text-lg font-medium text-secondary-900 mb-2">Engin merki fundust</h3>
            <p className="text-secondary-500">Prófaðu að breyta leitinni eða síunum</p>
          </div>
        )}

        {/* Pagination */}
        {pagination.total > pagination.page_size && (
          <div className="flex items-center justify-center gap-2">
            <button
              onClick={() => dispatch(fetchRoadSigns({ ...filters, page_size: 100, page: pagination.page - 1 }))}
              disabled={pagination.page <= 1}
              className="btn-secondary"
            >
              Fyrri
            </button>
            <span className="text-secondary-600">
              Síða {pagination.page} af {Math.ceil(pagination.total / pagination.page_size)}
            </span>
            <button
              onClick={() => dispatch(fetchRoadSigns({ ...filters, page_size: 100, page: pagination.page + 1 }))}
              disabled={pagination.page >= Math.ceil(pagination.total / pagination.page_size)}
              className="btn-secondary"
            >
              Næsta
            </button>
          </div>
        )}

        {/* Sign Detail Modal */}
        {selectedSign && (
          <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50 animate-fade-in">
            <div className="bg-white rounded-xl shadow-xl max-w-2xl w-full max-h-[90vh] overflow-hidden animate-slide-up">
              {/* Modal Header */}
              <div className="flex items-center justify-between p-4 border-b border-secondary-200 sticky top-0 bg-white z-10">
                <div>
                  <span className="badge badge-secondary mr-2">{selectedSign.series}</span>
                  <span className="badge badge-primary">{selectedSign.shape}</span>
                </div>
                <button
                  onClick={() => setSelectedSign(null)}
                  className="p-2 rounded-lg hover:bg-secondary-100"
                >
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>

              {/* Modal Content */}
              <div className="p-6 overflow-y-auto max-h-[calc(90vh-80px)]">
                <div className="text-center mb-6">
                  <div className="w-48 h-48 bg-secondary-50 rounded-xl flex items-center justify-center mx-auto mb-4">
                    <SignImage key={selectedSign.code} sign={selectedSign} className="h-40" />
                  </div>
                  <h3 className="text-2xl font-bold text-secondary-900 mb-2">{selectedSign.name_icelandic}</h3>
                </div>

                <div className="space-y-4">
                  <div className="p-4 bg-secondary-50 rounded-xl">
                    <h4 className="font-medium text-secondary-900 mb-2">Lýsing</h4>
                    <p className="text-secondary-700">{selectedSign.description}</p>
                  </div>

                  <div className="grid grid-cols-2 gap-4">
                    <div className="p-4 bg-secondary-50 rounded-xl">
                      <h4 className="font-medium text-secondary-900 mb-2">Litir</h4>
                      <p className="text-secondary-700">{selectedSign.colors}</p>
                    </div>
                    <div className="p-4 bg-secondary-50 rounded-xl">
                      <h4 className="font-medium text-secondary-900 mb-2">Lögun</h4>
                      <p className="text-secondary-700">{selectedSign.shape}</p>
                    </div>
                  </div>

                  <div className="p-4 bg-secondary-50 rounded-xl">
                    <h4 className="font-medium text-secondary-900 mb-2">Flokkur</h4>
                    <p className="text-secondary-700">
                      {selectedSign.series} – {seriesNames[selectedSign.series] || 'Óþekkt'}
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default RoadSigns