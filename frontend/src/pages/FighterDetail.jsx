import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { User, MapPin, Ruler, Target } from 'lucide-react'
import api from '../services/api'

function FighterDetail() {
  const { id } = useParams()
  const [fighter, setFighter] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchFighter()
  }, [id])

  const fetchFighter = async () => {
    setLoading(true)
    try {
      const response = await api.get(`/v1/fighters/${id}`)
      setFighter(response.data)
    } catch (error) {
      console.error('Error fetching fighter:', error)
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

  if (!fighter) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-400 text-xl">Fighter not found</p>
      </div>
    )
  }

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      {/* Hero Section */}
      <div className="bg-mma-blackLight/50 backdrop-blur-sm rounded-xl border border-mma-gray p-8 mb-8">
        <div className="flex flex-col md:flex-row items-start gap-8">
          <div className="w-32 h-32 bg-mma-red/20 rounded-full flex items-center justify-center flex-shrink-0">
            <User className="w-16 h-16 text-mma-red" />
          </div>
          
          <div className="flex-1">
            <h1 className="text-4xl font-black text-white mb-2">
              {fighter.full_name}
            </h1>
            {fighter.nickname && (
              <p className="text-mma-red text-xl font-medium mb-4">{fighter.nickname}</p>
            )}
            
            <div className="flex flex-wrap gap-4 text-gray-400">
              {fighter.country && (
                <div className="flex items-center gap-2">
                  <MapPin className="w-4 h-4" />
                  {fighter.country}
                </div>
              )}
              {fighter.weight_class && (
                <div className="flex items-center gap-2">
                  <Target className="w-4 h-4" />
                  {fighter.weight_class}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
        {/* Record */}
        <div className="bg-mma-blackLight/30 backdrop-blur-sm rounded-xl border border-mma-gray p-6">
          <h3 className="text-lg font-bold text-gray-400 mb-4">RECORD</h3>
          <div className="flex items-center justify-between">
            <div className="text-center">
              <p className="text-4xl font-black text-mma-gold">{fighter.wins || 0}</p>
              <p className="text-gray-400 mt-2">Wins</p>
            </div>
            <div className="text-2xl text-mma-gray">-</div>
            <div className="text-center">
              <p className="text-4xl font-black text-mma-red">{fighter.losses || 0}</p>
              <p className="text-gray-400 mt-2">Losses</p>
            </div>
            <div className="text-2xl text-mma-gray">-</div>
            <div className="text-center">
              <p className="text-4xl font-black text-gray-400">{fighter.draws || 0}</p>
              <p className="text-gray-400 mt-2">Draws</p>
            </div>
          </div>
        </div>

        {/* Physical Stats */}
        {(fighter.height_cm || fighter.reach_cm || fighter.stance) && (
          <div className="bg-mma-blackLight/30 backdrop-blur-sm rounded-xl border border-mma-gray p-6">
            <h3 className="text-lg font-bold text-gray-400 mb-4">PHYSICAL STATS</h3>
            <div className="space-y-3">
              {fighter.height_cm && (
                <div className="flex items-center justify-between">
                  <span className="text-gray-400">Height</span>
                  <span className="text-white font-medium">{fighter.height_cm} cm</span>
                </div>
              )}
              {fighter.reach_cm && (
                <div className="flex items-center justify-between">
                  <span className="text-gray-400">Reach</span>
                  <span className="text-white font-medium">{fighter.reach_cm} cm</span>
                </div>
              )}
              {fighter.stance && (
                <div className="flex items-center justify-between">
                  <span className="text-gray-400">Stance</span>
                  <span className="text-white font-medium">{fighter.stance}</span>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default FighterDetail

