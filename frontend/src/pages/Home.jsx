import { Link } from 'react-router-dom'
import { Activity, TrendingUp, Shield, Zap, Calendar } from 'lucide-react'
import { useEffect, useState } from 'react'
import api from '../services/api'

function Home() {
  const [stats, setStats] = useState({
    fighters: 0,
    events: 0,
  })
  const [nextEvent, setNextEvent] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchStats()
  }, [])

  const fetchStats = async () => {
    try {
      // Fetch stats and next event
      const [statsRes, eventRes] = await Promise.all([
        api.get('/v1/fighters?page=1&page_size=1'),
        api.get('/v1/events/upcoming/next').catch(() => null)
      ])
      
      setStats({
        fighters: statsRes.data.total || 0,
        events: 0, // Would need separate stats endpoint
      })
      
      if (eventRes?.data) {
        setNextEvent(eventRes.data)
      }
    } catch (error) {
      console.error('Error fetching stats:', error)
    } finally {
      setLoading(false)
    }
  }

  const features = [
    {
      icon: Activity,
      title: 'Live Fighter Stats',
      description: 'Real-time statistics and performance metrics for every fighter.',
      color: 'text-mma-red',
    },
    {
      icon: TrendingUp,
      title: 'Performance Analytics',
      description: 'Deep dive into fighter metrics and historical data.',
      color: 'text-mma-redLight',
    },
    {
      icon: Shield,
      title: 'Event Tracking',
      description: 'Complete event history and upcoming fight cards.',
      color: 'text-mma-gold',
    },
    {
      icon: Zap,
      title: 'Fast & Accurate',
      description: 'Powered by comprehensive data aggregation.',
      color: 'text-mma-red',
    },
  ]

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
    <div className="octagon-bg">
      {/* Hero Section */}
      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="text-center">
          <h1 className="text-6xl md:text-8xl font-black mb-6">
            <span className="text-mma-red">MMA</span>
            <span className="text-white"> FANTASY</span>
          </h1>
          <p className="text-xl md:text-2xl text-gray-300 mb-8 max-w-3xl mx-auto">
            Your ultimate destination for fighter statistics, event information, and fight data
          </p>
          <div className="flex flex-wrap justify-center gap-4">
            <Link
              to="/fighters"
              className="px-8 py-4 bg-mma-red hover:bg-mma-redLight text-white font-bold rounded-lg transition-all hover:glow transform hover:scale-105"
            >
              Explore Fighters
            </Link>
            <Link
              to="/events"
              className="px-8 py-4 bg-mma-gray hover:bg-mma-grayLight text-white font-bold rounded-lg transition-all transform hover:scale-105"
            >
              View Events
            </Link>
          </div>
        </div>
      </div>

      {/* Stats Section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
          <div className="bg-mma-blackLight/50 backdrop-blur-sm rounded-xl border border-mma-gray p-8 hover:border-mma-red/50 transition-all">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-2xl font-bold text-white">Total Fighters</h3>
              <div className="w-12 h-12 bg-mma-red/20 rounded-lg flex items-center justify-center">
                <Activity className="w-6 h-6 text-mma-red" />
              </div>
            </div>
            <p className="text-4xl font-black text-mma-red">{stats.fighters.toLocaleString()}+</p>
            <p className="text-gray-400 mt-2">Active fighters tracked</p>
          </div>

          {nextEvent && (
            <div className="bg-mma-blackLight/50 backdrop-blur-sm rounded-xl border border-mma-gray p-8 hover:border-mma-red/50 transition-all">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-2xl font-bold text-white">Next Event</h3>
                <div className="w-12 h-12 bg-mma-red/20 rounded-lg flex items-center justify-center">
                  <Calendar className="w-6 h-6 text-mma-red" />
                </div>
              </div>
              <p className="text-xl font-bold text-white mb-2">{nextEvent.event_name}</p>
              <Link
                to={`/events/${nextEvent.event_id}`}
                className="text-mma-red hover:text-mma-redLight transition-colors"
              >
                View details →
              </Link>
            </div>
          )}
        </div>

        {/* Features */}
        <div className="mt-16">
          <h2 className="text-3xl font-bold text-center mb-12">Why Choose MMA Fantasy?</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {features.map((feature, index) => {
              const Icon = feature.icon
              return (
                <div
                  key={index}
                  className="bg-mma-blackLight/30 backdrop-blur-sm rounded-xl border border-mma-gray p-6 hover:border-mma-red/50 transition-all group"
                >
                  <Icon className={`w-10 h-10 mb-4 ${feature.color} group-hover:scale-110 transition-transform`} />
                  <h3 className="text-xl font-bold text-white mb-2">{feature.title}</h3>
                  <p className="text-gray-400">{feature.description}</p>
                </div>
              )
            })}
          </div>
        </div>
      </div>
    </div>
  )
}

export default Home

