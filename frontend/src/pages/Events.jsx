import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { Calendar, MapPin, Clock, Trophy } from 'lucide-react'
import api from '../services/api'
import { format } from 'date-fns'

function Events() {
  const [events, setEvents] = useState([])
  const [loading, setLoading] = useState(true)
  const [status, setStatus] = useState('upcoming')

  useEffect(() => {
    fetchEvents()
  }, [status])

  const fetchEvents = async () => {
    setLoading(true)
    try {
      const response = await api.get('/v1/events', {
        params: { status, page: 1, page_size: 20 }
      })
      setEvents(response.data.data)
    } catch (error) {
      console.error('Error fetching events:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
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
          <span className="text-mma-red">EVENTS</span>
        </h1>
        <p className="text-gray-400 text-lg">View upcoming and historical MMA events</p>
      </div>

      {/* Status Tabs */}
      <div className="flex gap-4 mb-8">
        {['upcoming', 'recent', 'all'].map((tab) => (
          <button
            key={tab}
            onClick={() => setStatus(tab)}
            className={`px-6 py-3 rounded-lg font-medium capitalize transition-all ${
              status === tab
                ? 'bg-mma-red text-white'
                : 'bg-mma-blackLight text-gray-400 hover:text-white hover:bg-mma-gray'
            }`}
          >
            {tab}
          </button>
        ))}
      </div>

      {/* Events Grid */}
      <div className="space-y-6">
        {events.map((event) => (
          <Link
            key={event.event_id}
            to={`/events/${event.event_id}`}
            className="block group bg-mma-blackLight/50 backdrop-blur-sm border border-mma-gray rounded-xl p-6 hover:border-mma-red/50 transition-all hover:glow-sm"
          >
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
              <div className="flex-1">
                <h3 className="text-2xl font-bold text-white mb-2 group-hover:text-mma-red transition-colors">
                  {event.event_name}
                </h3>
                
                <div className="flex flex-wrap gap-4 text-gray-400">
                  {event.event_date && (
                    <div className="flex items-center gap-2">
                      <Calendar className="w-4 h-4" />
                      {format(new Date(event.event_date), 'MMMM dd, yyyy')}
                    </div>
                  )}
                  {event.location && (
                    <div className="flex items-center gap-2">
                      <MapPin className="w-4 h-4" />
                      {event.location}
                    </div>
                  )}
                </div>
              </div>

              <div className="flex items-center gap-4">
                <div className="w-16 h-16 bg-mma-red/20 rounded-full flex items-center justify-center">
                  <Trophy className="w-8 h-8 text-mma-red" />
                </div>
              </div>
            </div>
          </Link>
        ))}
      </div>

      {events.length === 0 && (
        <div className="text-center py-16">
          <p className="text-gray-400 text-xl">No {status} events found</p>
        </div>
      )}
    </div>
  )
}

export default Events

