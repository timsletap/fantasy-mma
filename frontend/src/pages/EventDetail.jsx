import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { Calendar, MapPin } from 'lucide-react'
import api from '../services/api'
import { format } from 'date-fns'

function EventDetail() {
  const { id } = useParams()
  const [event, setEvent] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchEvent()
  }, [id])

  const fetchEvent = async () => {
    setLoading(true)
    try {
      const response = await api.get(`/v1/events/${id}`)
      setEvent(response.data)
    } catch (error) {
      console.error('Error fetching event:', error)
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

  if (!event) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-400 text-xl">Event not found</p>
      </div>
    )
  }

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="bg-mma-blackLight/50 backdrop-blur-sm rounded-xl border border-mma-gray p-8">
        <h1 className="text-4xl font-black text-white mb-6">{event.event_name}</h1>
        
        <div className="space-y-4 mb-8">
          {event.event_date && (
            <div className="flex items-center gap-3 text-gray-300">
              <Calendar className="w-5 h-5" />
              {format(new Date(event.event_date), 'EEEE, MMMM dd, yyyy')}
            </div>
          )}
          {event.location && (
            <div className="flex items-center gap-3 text-gray-300">
              <MapPin className="w-5 h-5" />
              {event.location}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default EventDetail

