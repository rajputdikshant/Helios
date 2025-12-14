# NASA DONKI API Integration Guide

This document explains how the Helios-Watch project integrates with NASA's DONKI (Database Of Notifications, Knowledge, Information) API.

## Overview

The NASA DONKI API provides comprehensive space weather data including:
- Solar Flares (FLR)
- Coronal Mass Ejections (CME)
- Geomagnetic Storms (GST)
- Solar Energetic Particles (SEP)
- And more...

## Implementation

### Service Class: `DONKIService`

Located in `nasa_donki.py`, this class provides a clean interface to all DONKI endpoints.

#### Key Features:

1. **Date Range Validation**
   - Automatically validates and adjusts date ranges
   - Enforces 30-day maximum limit per API requirements
   - Handles edge cases (future dates, swapped dates)

2. **Error Handling**
   - Timeout handling (30-second default)
   - HTTP error handling with specific messages
   - JSON parsing error handling
   - Graceful degradation (returns empty list on error)

3. **Multiple Endpoints**
   - `get_solar_flares()` - Solar flare data
   - `get_coronal_mass_ejections()` - CME data
   - `get_geomagnetic_storms()` - GST data
   - `get_solar_energetic_particles()` - SEP data
   - `get_notifications()` - Space weather notifications
   - `get_cme_analysis()` - Detailed CME analysis

### Usage Examples

#### Basic Solar Flare Fetching

```python
from nasa_donki import DONKIService

service = DONKIService(api_key="YOUR_API_KEY")
flares = service.get_solar_flares(
    start_date="2024-01-01",
    end_date="2024-01-08"
)
```

#### Fetching Multiple Data Types

```python
# Get all space weather events for the last 7 days
flares = service.get_solar_flares()
cme = service.get_coronal_mass_ejections()
storms = service.get_geomagnetic_storms()
```

#### Using Default Date Ranges

```python
# Automatically uses last 30 days
flares = service.get_solar_flares()

# Automatically uses last 7 days for notifications
notifications = service.get_notifications()
```

### API Endpoints in FastAPI

#### `/raw-data`
Get raw space weather data:
```bash
GET /raw-data?days=7&data_type=FLR
GET /raw-data?days=7&data_type=CME
GET /raw-data?days=7&data_type=GST
GET /raw-data?days=7&data_type=SEP
GET /raw-data?days=7&data_type=notifications
```

#### `/space-weather-summary`
Get comprehensive summary:
```bash
GET /space-weather-summary?days=7
```

### Data Processing

#### Extracting Flare Energies

The `extract_flare_energies()` helper function safely extracts peak flux values:

```python
from nasa_donki import extract_flare_energies

flare_data = service.get_solar_flares()
energies = extract_flare_energies(flare_data)
# Returns list of peak flux values for power law analysis
```

### Error Handling

The service handles various error scenarios:

1. **API Key Issues**: Returns empty list, logs error
2. **Rate Limiting**: Logs warning, returns empty list
3. **Network Errors**: Timeout after 30 seconds, logs error
4. **Invalid Dates**: Auto-corrects to valid range
5. **Empty Responses**: Returns empty list (not an error)

### Best Practices

1. **Always check for empty results**:
   ```python
   flares = service.get_solar_flares()
   if not flares:
       logger.warning("No flare data available")
   ```

2. **Use appropriate date ranges**:
   - Default 30 days for most endpoints
   - 7 days for notifications
   - Don't exceed 30 days (API limit)

3. **Handle API key properly**:
   - Use environment variables
   - DEMO_KEY has strict rate limits
   - Get your own key for production

### API Rate Limits

- **DEMO_KEY**: Very limited (use for testing only)
- **Personal Key**: Much higher limits (get free at https://api.nasa.gov/)

### Future Enhancements

Potential improvements:
- Caching for frequently accessed data
- Async/await for parallel requests
- Webhook support for real-time updates
- Data persistence to database
- Historical trend analysis

