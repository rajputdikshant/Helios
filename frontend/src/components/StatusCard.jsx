import { motion } from 'framer-motion'

const StatusCard = ({ title, value, icon: Icon, color }) => {
  const colorClasses = {
    green: 'from-green-500 to-emerald-600',
    red: 'from-red-500 to-rose-600',
    yellow: 'from-yellow-500 to-amber-600',
    blue: 'from-blue-500 to-cyan-600',
    orange: 'from-orange-500 to-red-600',
  }

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      whileHover={{ scale: 1.02 }}
      className="bg-space-blue/30 backdrop-blur-sm rounded-xl p-6 border border-space-light/20"
    >
      <div className="flex items-center justify-between mb-2">
        <p className="text-sm text-gray-400">{title}</p>
        {Icon && (
          <div className={`p-2 rounded-lg bg-gradient-to-br ${colorClasses[color] || colorClasses.blue}`}>
            <Icon className="w-4 h-4 text-white" />
          </div>
        )}
      </div>
      <p className={`text-3xl font-bold bg-gradient-to-r ${colorClasses[color] || colorClasses.blue} bg-clip-text text-transparent`}>
        {value}
      </p>
    </motion.div>
  )
}

export default StatusCard

