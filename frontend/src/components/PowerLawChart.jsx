import { useMemo } from 'react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import { TrendingUp } from 'lucide-react'
import { classTypeToFlux } from '../utils/flare'

const PowerLawChart = ({ status, rawData }) => {
  const chartData = useMemo(() => {
    if (!rawData?.data || rawData.data.length === 0) {
      return []
    }

    // Extract flare energies and create power law visualization
    const energies = rawData.data
      .map(flare => {
        if (typeof flare.computedFlux === 'number') {
          return flare.computedFlux
        }
        return classTypeToFlux(flare.classType)
      })
      .filter(flux => typeof flux === 'number' && flux > 0)
      .sort((a, b) => b - a)

    if (energies.length === 0) return []

    // Create rank-frequency data for power law
    return energies.map((energy, index) => ({
      rank: index + 1,
      energy: energy,
      logRank: Math.log10(index + 1),
      logEnergy: Math.log10(energy),
    }))
  }, [rawData])

  if (chartData.length === 0) {
    return (
      <div className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20">
        <div className="flex items-center gap-3 mb-4">
          <TrendingUp className="w-6 h-6 text-space-accent" />
          <h3 className="text-xl font-semibold">Power Law Distribution</h3>
        </div>
        <p className="text-gray-400">No data available. Run an analysis to see the chart.</p>
      </div>
    )
  }

  return (
    <div className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20">
      <div className="flex items-center gap-3 mb-4">
        <TrendingUp className="w-6 h-6 text-space-accent" />
        <h3 className="text-xl font-semibold">Power Law Distribution</h3>
        {status?.power_law_analysis?.anomaly_detected && (
          <span className="ml-auto px-2 py-1 rounded bg-red-500/20 text-red-400 text-xs">
            Anomaly
          </span>
        )}
      </div>
      
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#2d3561" />
            <XAxis 
              dataKey="logRank" 
              stroke="#9ca3af"
              label={{ value: 'Log(Rank)', position: 'insideBottom', offset: -5, fill: '#9ca3af' }}
            />
            <YAxis 
              dataKey="logEnergy" 
              stroke="#9ca3af"
              label={{ value: 'Log(Energy)', angle: -90, position: 'insideLeft', fill: '#9ca3af' }}
            />
            <Tooltip 
              contentStyle={{ 
                backgroundColor: '#1a1f3a', 
                border: '1px solid #2d3561',
                borderRadius: '8px',
                color: '#ffffff'
              }}
            />
            <Legend />
            <Line 
              type="monotone" 
              dataKey="logEnergy" 
              stroke="#4f9cf9" 
              strokeWidth={2}
              dot={{ fill: '#4f9cf9', r: 3 }}
              name="Flare Energy"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
      
      {status?.power_law_analysis && (
        <div className="mt-4 p-3 bg-space-dark/50 rounded-lg">
          <p className="text-sm text-gray-400">
            <span className="text-space-accent">Alpha:</span> {status.power_law_analysis.alpha || 'N/A'} 
            {status.power_law_analysis.alpha && status.power_law_analysis.alpha < 1.5 && (
              <span className="ml-2 text-red-400">⚠️ Below threshold (1.5)</span>
            )}
          </p>
        </div>
      )}
    </div>
  )
}

export default PowerLawChart

