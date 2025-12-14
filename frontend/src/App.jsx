import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import Dashboard from './components/Dashboard'
import Header from './components/Header'
import StarField from './components/StarField'

function App() {
  return (
    <div className="min-h-screen relative overflow-hidden">
      <StarField />
      <div className="relative z-10">
        <Header />
        <Dashboard />
      </div>
    </div>
  )
}

export default App

