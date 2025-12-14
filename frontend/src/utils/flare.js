const CLASS_SCALE = {
  X: 1e-4,
  M: 1e-5,
  C: 1e-6,
  B: 1e-7,
  A: 1e-8,
}

export const classTypeToFlux = (classType) => {
  if (!classType || typeof classType !== 'string') {
    return null
  }

  const trimmed = classType.trim().toUpperCase()
  if (!trimmed || trimmed.length < 2) {
    return null
  }

  const scale = CLASS_SCALE[trimmed[0]]
  if (!scale) {
    return null
  }

  const magnitude = parseFloat(trimmed.slice(1))
  if (Number.isNaN(magnitude)) {
    return null
  }

  return magnitude * scale
}

