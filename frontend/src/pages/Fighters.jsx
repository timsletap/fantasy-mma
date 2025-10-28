import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { Search, Filter, User } from 'lucide-react'
import api from '../services/api'

function Fighters() {
  const [fighters, setFighters] = useState([])
  const [loading, setLoading] = useState(true)
  const [page, setPage] = useState(1)
  const [totalPages, setTotalPages] = useState(1)
  const [searchTerm, setSearchTerm] = useState('')
  const [weightClassFilter, setWeightClassFilter] = useState('all')

  const weightClasses = [
    'all', 'Strawweight', 'Flyweight', 'Bantamweight',
    'Featherweight', 'Lightweight', 'Welterweight',
    'Middleweight', 'Light Heavyweight', 'Heavyweight'
  ]

  useEffect(() => {
    fetchFighters()
  }, [page, searchTerm, weightClassFilter])

  const fetchFighters = async () => {
    setLoading(true)
    try {
      const params = {
        page,
        page_size: 20,
        search: searchTerm || undefined,
      }
      
      if (weightClassFilter !== 'all') {
        params.weight_class = weightClassFilter
      }

      const response = await api.get('/v1/fighters', { params })
      setFighters(response.data.data)
      setTotalPages(response.data.total_pages)
    } catch (error) {
      console.error('Error fetching fighters:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading && fighters.length === 0) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-pulse">
          <div className="w-16 h-16 border-4 border-mma-red/30 border-t-mma-red rounded-full" />
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="mb-8">
        <h1 className="text-5xl font-black text-white mb-4">
          <span className="text-mma-red">FIGHTERS</span>
        </h1>
        <p className="text-gray-400 text-lg">Browse comprehensive fighter profiles and statistics</p>
      </div>

      {/* Filters */}
      <div className="mb-8 flex flex-col sm:flex-row gap-4">
        <div className="flex-1 relative">
          <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
          <input
            type="text"
            placeholder="Search fighters..."
            value={searchTerm}
            onChange={(e) => {
              setSearchTerm(e.target.value)
              setPage(1)
            }}
            className="w-full pl-12 pr-4 py-3 bg-mma-blackLight border border-mma-gray rounded-lg text-white placeholder-gray-500 focus:outline-none focus:border-mma-red"
          />
        </div>
        
        <div className="relative">
          <Filter className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
          <select
            value={weightClassFilter}
            onChange={(e) => {
              setWeightClassFilter(e.target.value)
              setPage(1)
            }}
            className="pl-12 pr-10 py-3 bg-mma-blackLight border border-mma-gray rounded-lg text-white appearance-none focus:outline-none focus:border-mma-red cursor-pointer"
          >
            {weightClasses.map(wc => (
              <option key={wc} value={wc} className="capitalize">
                {wc}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Fighter Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        {fighters.map((fighter) => (
          <Link
            key={fighter.fighter_id}
            to={`/fighters/${fighter.fighter_id}`}
            className="group bg-mma-blackLight/50 backdrop-blur-sm border border-mma-gray rounded-xl p-6 hover:border-mma-red/50 transition-all hover:glow-sm"
          >
            <div className="flex items-start justify-between mb-4">
              <div>
                <h3 className="text-xl font-bold text-white group-hover:text-mma-red transition-colors">
                  {fighter.full_name}
                </h3>
                {fighter.nickname && (
                  <p className="text-mma-red font-medium mt-1">{fighter.nickname}</p>
                )}
              </div>
              <div className="w-12 h-12 bg-mma-red/20 rounded-full flex items-center justify-center">
                <User className="w-6 h-6 text-mma-red" />
              </div>
            </div>

            <div className="space-y-2">
              {fighter.weight_class && (
                <div className="flex items-center justify-between">
                  <span className="text-gray-400">Weight Class</span>
                  <span className="text-white font-medium">{fighter.weight_class}</span>
                </div>
              )}
              <div className="flex items-center justify-between">
                <span className="text-gray-400">Record</span>
                <span className="text-mma-gold font-bold">
                  {fighter.wins || 0}-{fighter.losses || 0}-{fighter.draws || 0}
                </span>
              </div>
              {fighter.country && (
                <div className="flex items-center justify-between">
                  <span className="text-gray-400">Country</span>
                  <span className="text-white">{fighter.country}</span>
                </div>
              )}
            </div>
          </Link>
        ))}
      </div>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex justify-center items-center gap-2">
          <button
            onClick={() => setPage(p => Math.max(1, p - 1))}
            disabled={page === 1}
            className="px-4 py-2 bg-mma-blackLight border border-mma-gray rounded-lg text-white disabled:opacity-50 disabled:cursor-not-allowed hover:border-mma-red transition-all"
          >
            Previous
          </button>
          <span className="text-gray-400 px-4">
            Page {page} of {totalPages}
          </span>
          <button
            onClick={() => setPage(p => Math.min(totalPages, p + 1))}
            disabled={page === totalPages}
            className="px-4 py-2 bg-mma-blackLight border border-mma-gray rounded-lg text-white disabled:opacity-50 disabled:cursor-not-allowed hover:border-mma-red transition-all"
          >
            Next
          </button>
        </div>
      )}
    </div>
  )
}

export default Fighters

