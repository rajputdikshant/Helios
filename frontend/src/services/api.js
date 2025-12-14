import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// export const triggerAnalysis = async (dateRange = 'last_7_days') => {
//   const response = await api.post(`/trigger-analysis?date_range=${dateRange}`)
//   return response.data
// }

export const triggerAnalysis = async ({
  dateRange = 'last_7_days',
  startDate,
  endDate,
} = {}) => {
  const params = new URLSearchParams()
  params.append('date_range', dateRange)
  if (startDate && endDate) {
    params.append('start_date', startDate)
    params.append('end_date', endDate)
  }
  const response = await api.post(`/trigger-analysis?${params.toString()}`)
  return response.data
}

export const getStatus = async () => {
  const response = await api.get('/status')
  return response.data
}

export const getRawData = async (days = 7, dataType = 'FLR') => {
  const response = await api.get(`/raw-data?days=${days}&data_type=${dataType}`)
  return response.data
}

export const getSpaceWeatherSummary = async (days = 7) => {
  const response = await api.get(`/space-weather-summary?days=${days}`)
  return response.data
}

export const healthCheck = async () => {
  const response = await api.get('/health')
  return response.data
}

export default api

