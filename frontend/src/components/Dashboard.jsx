import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Play, AlertTriangle, CheckCircle, Loader } from 'lucide-react'
import AnalysisCard from './AnalysisCard'
import StatusCard from './StatusCard'
import PowerLawChart from './PowerLawChart'
import FlareList from './FlareList'
import { triggerAnalysis, getStatus, getRawData } from '../services/api'

const Dashboard = () => {
  const [status, setStatus] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [isPolling, setIsPolling] = useState(false)
  const [rawData, setRawData] = useState(null)
  const [startDate, setStartDate] = useState('')
  const [endDate, setEndDate] = useState('')

  useEffect(() => {
    loadStatus()
    loadRawData()
  }, [])

  const loadStatus = async () => {
    try {
      const data = await getStatus()
      setStatus(data)
    } catch (error) {
      console.error('Error loading status:', error)
    }
  }

  const loadRawData = async () => {
    try {
      const data = await getRawData(7)
      setRawData(data)
    } catch (error) {
      console.error('Error loading raw data:', error)
    }
  }

  const handleTriggerAnalysis = async () => {
    setIsLoading(true)
    try {
      const hasCustomRange = startDate && endDate
      await triggerAnalysis({
        dateRange: hasCustomRange ? 'custom' : 'last_7_days',
        startDate: hasCustomRange ? startDate : undefined,
        endDate: hasCustomRange ? endDate : undefined,
      })
      setIsPolling(true)

      const pollInterval = setInterval(async () => {
        const result = await getStatus()
        setStatus(result)

        if (result.status === 'completed' || result.status === 'error') {
          clearInterval(pollInterval)
          setIsPolling(false)
          setIsLoading(false)
          loadRawData()
        }
      }, 3000)

      setTimeout(() => {
        clearInterval(pollInterval)
        setIsPolling(false)
        setIsLoading(false)
      }, 120000)
    } catch (error) {
      console.error('Error triggering analysis:', error)
      setIsLoading(false)
      setIsPolling(false)
    }
  }

  return (
    <div className="max-w-7xl mx-auto p-6 space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
        className="bg-space-blue/30 backdrop-blur-sm rounded-2xl p-6 border border-space-light/20"
      >
        <div className="flex items-center justify-between gap-4 flex-wrap">
          <div>
            <h2 className="text-xl font-semibold mb-2">Solar Flare Analysis</h2>
            <p className="text-gray-400 text-sm">
              Trigger an AI-powered analysis of solar flares over a selectable date range
            </p>
            <div className="mt-3 flex items-center gap-2 flex-wrap text-sm text-gray-300">
              <div className="flex items-center gap-2">
                <span className="text-gray-400">Start:</span>
                <input
                  type="date"
                  value={startDate}
                  onChange={(e) => setStartDate(e.target.value)}
                  className="bg-space-dark/70 border border-space-light/30 rounded-md px-2 py-1 text-sm focus:outline-none focus:ring-1 focus:ring-space-accent"
                />
              </div>
              <div className="flex items-center gap-2">
                <span className="text-gray-400">End:</span>
                <input
                  type="date"
                  value={endDate}
                  onChange={(e) => setEndDate(e.target.value)}
                  className="bg-space-dark/70 border border-space-light/30 rounded-md px-2 py-1 text-sm focus:outline-none focus:ring-1 focus:ring-space-accent"
                />
              </div>
              <span className="text-xs text-gray-500">
                Leave both empty to analyze the last 7 days.
              </span>
            </div>
          </div>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={handleTriggerAnalysis}
            disabled={isLoading || isPolling}
            className="flex items-center gap-2 px-6 py-3 bg-gradient-to-r from-space-accent to-blue-600 rounded-lg font-medium disabled:opacity-50 disabled:cursor-not-allowed shadow-lg shadow-space-accent/20"
          >
            {isLoading || isPolling ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                <span>Analyzing...</span>
              </>
            ) : (
              <>
                <Play className="w-5 h-5" />
                <span>Start Analysis</span>
              </>
            )}
          </motion.button>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <StatusCard
          title="Analysis Status"
          value={status?.status || 'Pending'}
          icon={status?.status === 'completed' ? CheckCircle : status?.status === 'error' ? AlertTriangle : Loader}
          color={status?.status === 'completed' ? 'green' : status?.status === 'error' ? 'red' : 'yellow'}
        />
        <StatusCard
          title="Total Flares"
          value={rawData?.count || status?.data_summary?.total_flares || 0}
          icon={null}
          color="blue"
        />
        <StatusCard
          title="Power Law Alpha"
          value={
            status?.power_law_analysis?.alpha
              ? status.power_law_analysis.alpha.toFixed(3)
              : 'N/A'
          }
          icon={null}
          color={status?.power_law_analysis?.anomaly_detected ? 'orange' : 'green'}
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3 }}
          className="lg:col-span-1"
        >
          <AnalysisCard status={status} />
        </motion.div>

        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.4 }}
          className="lg:col-span-1"
        >
          <PowerLawChart status={status} rawData={rawData} />
        </motion.div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
      >
        <FlareList rawData={rawData} />
      </motion.div>
    </div>
  )
}

export default Dashboard