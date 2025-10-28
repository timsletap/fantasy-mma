import { useState } from 'react'
import { Search as SearchIcon, User, Calendar } from 'lucide-react'
import { Link } from 'react-router-dom'
import api from '../services/api'

function Search() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState({ fighters: [], events: [] })
  const [loading, setLoading] = useState(false)

  const handleSearch = async (e) => {
    e.preventDefault()
    if (!query.trim()) return

    setLoading(true)
    try {
      const response = await api.get('/v1/search', { params: { q: query } })
      setResults(response.data)
    } catch (error) {
      console.error('Error searching:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <h1 className="text-5xl font-black text-white mb-8 text-center">
        <span className="text-mma-red">SEARCH</span>
      </h1>

      {/* Search Form */}
      <form onSubmit={handleSearch} className="mb-12">
        <div className="relative">
          <SearchIcon className="absolute left-4 top-1/2 transform -translate-y-1/2 w-6 h-6 text-gray-400" />
          <input
            type="text"
            placeholder="Search fighters, events..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="w-full pl-14 pr-6 py-4 bg-mma-blackLight border-2 border-mma-gray rounded-xl text-white text-lg placeholder-gray-500 focus:outline-none focus:border-mma-red transition-all"
          />
          <button
            type="submit"
            className="absolute right-2 top-1/2 transform -translate-y-1/2 px-6 py-2 bg-mma-red hover:bg-mma-redLight text-white font-bold rounded-lg transition-all"
            disabled={loading}
          >
            {loading ? 'Searching...' : 'Search'}
          </button>
        </div>
      </form>

      {/* Results */}
      {results.fighters.length > 0 && (
        <div className="mb-8">
          <h2 className="text-2xl font-bold text-white mb-4 flex items-center gap-2">
            <User className="w-6 h-6 text-mma-red" />
            Fighters
          </h2>
          <div className="space-y-3">
            {results.fighters.map((fighter) => (
              <Link
                key={fighter.fighter_id}
                to={`/fighters/${fighter.fighter_id}`}
                className="block bg-mma-blackLight/30 backdrop-blur-sm border border-mma-gray rounded-xl p-4 hover:border-mma-red/50 transition-all"
              >
                <p className="text-white font-medium">{fighter.full_name}</p>
                {fighter.weight_class && (
                  <p className="text-gray-400 text-sm">{fighter.weight_class}</p>
                )}
              </Link>
            ))}
          </div>
        </div>
      )}

      {results.events.length > 0 && (
        <div>
          <h2 className="text-2xl font-bold text-white mb-4 flex items-center gap-2">
            <Calendar className="w-6 h-6 text-mma-red" />
            Events
          </h2>
          <div className="space-y-3">
            {results.events.map((event) => (
              <Link
                key={event.event_id}
                to={`/events/${event.event_id}`}
                className="block bg-mma-blackLight/30 backdrop-blur-sm border border-mma-gray rounded-xl p-4 hover:border-mma-red/50 transition-all"
              >
                <p className="text-white font-medium">{event.event_name}</p>
                {event.event_date && (
                  <p className="text-gray-400 text-sm">
                    {new Date(event.event_date).toLocaleDateString()}
                </p>
                )}
              </Link>
            ))}
          </div>
        </div>
      )}

      {query && !loading && results.fighters.length === 0 && results.events.length === 0 && (
        <div className="text-center py-16">
          <p className="text-gray-400 text-xl">No results found</p>
        </div>
      )}
    </div>
  )
}

export default Search

