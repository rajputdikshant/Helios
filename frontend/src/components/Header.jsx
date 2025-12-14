import { Sun, Activity } from 'lucide-react'
import { motion } from 'framer-motion'

const Header = () => {
  return (
    <motion.header
      initial={{ y: -50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.5 }}
      className="relative z-20 p-6 border-b border-space-light/30 bg-space-dark/50 backdrop-blur-sm"
    >
      <div className="max-w-7xl mx-auto flex items-center justify-between">
        <div className="flex items-center gap-3">
          <motion.div
            animate={{ rotate: 360 }}
            transition={{ duration: 20, repeat: Infinity, ease: "linear" }}
            className="relative"
          >
            <Sun className="w-10 h-10 text-space-gold" />
            <div className="absolute inset-0 bg-space-gold/20 rounded-full blur-xl animate-pulse-slow" />
          </motion.div>
          <div>
            <h1 className="text-2xl font-bold bg-gradient-to-r from-space-gold to-space-orange bg-clip-text text-transparent">
              Helios-Watch
            </h1>
            <p className="text-sm text-gray-400">Agentic Space Weather Analyst</p>
          </div>
        </div>
        <div className="flex items-center gap-2 px-4 py-2 rounded-lg bg-space-blue/50 border border-space-light/20">
          <Activity className="w-4 h-4 text-green-400" />
          <span className="text-sm text-gray-300">Live Monitoring</span>
        </div>
      </div>
    </motion.header>
  )
}

export default Header

