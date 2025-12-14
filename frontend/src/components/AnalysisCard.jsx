import { motion } from 'framer-motion'
import { FileText, AlertCircle, CheckCircle2, XCircle } from 'lucide-react'

const AnalysisCard = ({ status }) => {
  if (!status || status.status === 'pending') {
    return (
      <div className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20">
        <div className="flex items-center gap-3 mb-4">
          <FileText className="w-6 h-6 text-space-accent" />
          <h3 className="text-xl font-semibold">Analysis Report</h3>
        </div>
        <p className="text-gray-400">No analysis has been run yet. Click "Start Analysis" to begin.</p>
      </div>
    )
  }

  if (status.status === 'error') {
    return (
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-red-500/30"
      >
        <div className="flex items-center gap-3 mb-4">
          <XCircle className="w-6 h-6 text-red-500" />
          <h3 className="text-xl font-semibold text-red-400">Analysis Error</h3>
        </div>
        <p className="text-gray-300">{status.error || 'An error occurred during analysis'}</p>
      </motion.div>
    )
  }

  const anomalyDetected = status.power_law_analysis?.anomaly_detected
  const riskLevel = anomalyDetected ? 'HIGH' : status.data_summary?.total_flares > 10 ? 'MEDIUM' : 'LOW'

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20"
    >
      <div className="flex items-center gap-3 mb-4">
        <FileText className="w-6 h-6 text-space-accent" />
        <h3 className="text-xl font-semibold">Analysis Report</h3>
        {anomalyDetected ? (
          <span className="ml-auto px-3 py-1 rounded-full bg-red-500/20 text-red-400 text-sm font-medium border border-red-500/30">
            ⚠️ Anomaly Detected
          </span>
        ) : (
          <span className="ml-auto px-3 py-1 rounded-full bg-green-500/20 text-green-400 text-sm font-medium border border-green-500/30">
            ✓ Normal Activity
          </span>
        )}
      </div>

      <div className="space-y-4">
        <div>
          <p className="text-sm text-gray-400 mb-1">Date Range</p>
          <p className="text-gray-200">{status.date_range || 'N/A'}</p>
        </div>

        <div>
          <p className="text-sm text-gray-400 mb-1">Risk Level</p>
          <div className="flex items-center gap-2">
            <div className={`px-3 py-1 rounded-lg font-medium ${
              riskLevel === 'HIGH' ? 'bg-red-500/20 text-red-400 border border-red-500/30' :
              riskLevel === 'MEDIUM' ? 'bg-yellow-500/20 text-yellow-400 border border-yellow-500/30' :
              'bg-green-500/20 text-green-400 border border-green-500/30'
            }`}>
              {riskLevel}
            </div>
          </div>
        </div>

        {status.power_law_analysis && (
          <div>
            <p className="text-sm text-gray-400 mb-1">Power Law Analysis</p>
            <div className="bg-space-dark/50 rounded-lg p-3 space-y-1">
              <p className="text-gray-300">
                <span className="text-space-accent">Alpha:</span> {status.power_law_analysis.alpha || 'N/A'}
              </p>
              {status.power_law_analysis.r_squared && (
                <p className="text-gray-300 text-sm">
                  <span className="text-space-accent">R²:</span> {status.power_law_analysis.r_squared}
                </p>
              )}
              <p className="text-gray-300 text-sm">
                <span className="text-space-accent">Interpretation:</span> {status.power_law_analysis.interpretation || 'N/A'}
              </p>
            </div>
          </div>
        )}

        {status.alert && (
          <div>
            <p className="text-sm text-gray-400 mb-2">🚨 Space Weather Alert</p>
            <div className={`rounded-lg p-4 border-2 ${
              status.alert.level === 'WARNING' || status.alert.level === 'HIGH' 
                ? 'bg-red-500/10 border-red-500/50' 
                : status.alert.level === 'INFO' || status.alert.level === 'MEDIUM'
                ? 'bg-yellow-500/10 border-yellow-500/50'
                : 'bg-blue-500/10 border-blue-500/50'
            }`}>
              <div className="mb-2">
                <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                  status.alert.level === 'WARNING' || status.alert.level === 'HIGH'
                    ? 'bg-red-500/20 text-red-400'
                    : status.alert.level === 'INFO' || status.alert.level === 'MEDIUM'
                    ? 'bg-yellow-500/20 text-yellow-400'
                    : 'bg-blue-500/20 text-blue-400'
                }`}>
                  {status.alert.level || 'INFO'}
                </span>
              </div>
              <h4 className="text-lg font-semibold text-white mb-2">
                {status.alert.headline || 'Space Weather Alert'}
              </h4>
              <p className="text-gray-300 whitespace-pre-wrap leading-relaxed">
                {status.alert.message || status.alert.description || 'No message available.'}
              </p>
            </div>
          </div>
        )}

        {status.agent_report && (
          <div>
            <p className="text-sm text-gray-400 mb-2">AI Agent Analysis Report</p>
            <div className="bg-space-dark/50 rounded-lg p-4 max-h-64 overflow-y-auto">
              <pre className="text-sm text-gray-300 whitespace-pre-wrap font-sans">
                {status.agent_report}
              </pre>
            </div>
          </div>
        )}
      </div>
    </motion.div>
  )
}

export default AnalysisCard

