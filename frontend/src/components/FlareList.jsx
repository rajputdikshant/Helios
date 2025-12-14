import { motion } from 'framer-motion'
import { Zap, Calendar, Clock } from 'lucide-react'
import { classTypeToFlux } from '../utils/flare'

const FlareList = ({ rawData }) => {
  if (!rawData?.data || rawData.data.length === 0) {
    return (
      <div className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20">
        <h3 className="text-xl font-semibold mb-4">Recent Solar Flares</h3>
        <p className="text-gray-400">No flare data available.</p>
      </div>
    )
  }

  const getFlareClass = (classType) => {
    if (!classType) return 'Unknown'
    return classType.toUpperCase()
  }

  const getFlareColor = (classType) => {
    if (!classType) return 'gray'
    const firstChar = classType.charAt(0).toUpperCase()
    if (firstChar === 'X') return 'red'
    if (firstChar === 'M') return 'orange'
    if (firstChar === 'C') return 'yellow'
    return 'blue'
  }

  const flares = rawData.data.slice(0, 10) // Show last 10 flares

  return (
    <div className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20">
      <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
        <Zap className="w-5 h-5 text-space-gold" />
        Recent Solar Flares ({rawData.count} total)
      </h3>
      
      <div className="space-y-3 max-h-96 overflow-y-auto">
        {flares.map((flare, index) => {
          const flareClass = getFlareClass(flare.classType)
          const flareColor = getFlareColor(flare.classType)
          const peakFlux = typeof flare.computedFlux === 'number'
            ? flare.computedFlux
            : classTypeToFlux(flare.classType)
          
          const colorClasses = {
            red: 'bg-red-500/20 text-red-400 border-red-500/30',
            orange: 'bg-orange-500/20 text-orange-400 border-orange-500/30',
            yellow: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30',
            blue: 'bg-blue-500/20 text-blue-400 border-blue-500/30',
            gray: 'bg-gray-500/20 text-gray-400 border-gray-500/30',
          }

          return (
            <motion.div
              key={index}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: index * 0.05 }}
              className="bg-space-dark/50 rounded-lg p-4 border border-space-light/10 hover:border-space-light/30 transition-colors"
            >
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <div className={`px-3 py-1 rounded-lg font-bold border ${colorClasses[flareColor]}`}>
                    {flareClass}
                  </div>
                  <div>
                    <p className="text-sm text-gray-300">
                      Peak Flux: {peakFlux && peakFlux > 0 ? peakFlux.toExponential(2) : 'N/A'} W/m²
                    </p>
                    {flare.peakTime && (
                      <p className="text-xs text-gray-500 flex items-center gap-1 mt-1">
                        <Clock className="w-3 h-3" />
                        {new Date(flare.peakTime).toLocaleString()}
                      </p>
                    )}
                  </div>
                </div>
                {flare.beginTime && (
                  <div className="text-xs text-gray-500 flex items-center gap-1">
                    <Calendar className="w-3 h-3" />
                    {new Date(flare.beginTime).toLocaleDateString()}
                  </div>
                )}
              </div>
            </motion.div>
          )
        })}
      </div>
    </div>
  )
}

export default FlareList

