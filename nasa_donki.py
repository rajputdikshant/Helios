"""
NASA DONKI API Service
Comprehensive integration with NASA's Space Weather Database Of Notifications, Knowledge, Information
"""

import requests
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from enum import Enum

logger = logging.getLogger(__name__)

# NASA DONKI API Base URL
DONKI_BASE_URL = "https://api.nasa.gov/DONKI"


class DONKIEndpoint(Enum):
    """Available DONKI API endpoints"""
    FLR = "FLR"  # Solar Flare
    CME = "CME"  # Coronal Mass Ejection
    CME_ANALYSIS = "CMEAnalysis"  # CME Analysis
    GST = "GST"  # Geomagnetic Storm
    IPS = "IPS"  # Interplanetary Shock
    SEP = "SEP"  # Solar Energetic Particle
    MPC = "MPC"  # Magnetopause Crossing
    RBE = "RBE"  # Radiation Belt Enhancement
    HSS = "HSS"  # High Speed Stream
    WSA_ENLIL = "WSAEnlilSimulations"  # WSA+Enlil Simulation
    NOTIFICATIONS = "notifications"  # Notifications


class DONKIService:
    """Service class for interacting with NASA DONKI API"""
    
    def __init__(self, api_key: str = "DEMO_KEY"):
        """
        Initialize DONKI service
        
        Args:
            api_key: NASA API key (default: DEMO_KEY with rate limits)
        """
        self.api_key = api_key
        self.base_url = DONKI_BASE_URL
        self.timeout = 30
    
    def _make_request(self, endpoint: DONKIEndpoint, params: Dict) -> List[Dict]:
        """
        Make a request to DONKI API
        
        Args:
            endpoint: DONKI endpoint enum
            params: Request parameters
            
        Returns:
            List of event data or empty list on error
        """
        url = f"{self.base_url}/{endpoint.value}"
        params["api_key"] = self.api_key
        
        try:
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            # Handle empty responses
            if not isinstance(data, list):
                logger.warning(f"Unexpected response format from {endpoint.value}")
                return []
            
            logger.info(f"Fetched {len(data)} events from {endpoint.value}")
            return data
            
        except requests.exceptions.Timeout:
            logger.error(f"Timeout while fetching {endpoint.value}")
            return []
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP error fetching {endpoint.value}: {e}")
            if e.response.status_code == 403:
                logger.error("API key may be invalid or rate limited")
            return []
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching {endpoint.value}: {e}")
            return []
        except ValueError as e:
            logger.error(f"Error parsing JSON from {endpoint.value}: {e}")
            return []
    
    def _validate_date_range(self, start_date: str, end_date: str, max_days: int = 30) -> tuple:
        """
        Validate and adjust date range
        
        Args:
            start_date: Start date string (YYYY-MM-DD)
            end_date: End date string (YYYY-MM-DD)
            max_days: Maximum allowed days in range
            
        Returns:
            Tuple of (validated_start_date, validated_end_date)
        """
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")
            
            # Ensure start is before end
            if start > end:
                start, end = end, start
                logger.warning("Start date was after end date, swapped them")
            
            # Limit range to max_days
            days_diff = (end - start).days
            if days_diff > max_days:
                start = end - timedelta(days=max_days)
                logger.warning(f"Date range limited to {max_days} days")
            
            # Ensure dates are not in the future
            now = datetime.utcnow()
            if end > now:
                end = now
                if (end - start).days > max_days:
                    start = end - timedelta(days=max_days)
            
            return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")
            
        except ValueError as e:
            logger.error(f"Invalid date format: {e}")
            # Return default range (last 30 days)
            end = datetime.utcnow()
            start = end - timedelta(days=30)
            return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")
    
    def get_solar_flares(
        self, 
        start_date: Optional[str] = None, 
        end_date: Optional[str] = None
    ) -> List[Dict]:
        """
        Get solar flare data (FLR)
        
        Args:
            start_date: Start date (YYYY-MM-DD), defaults to 30 days ago
            end_date: End date (YYYY-MM-DD), defaults to today
            
        Returns:
            List of solar flare events
        """
        if not start_date or not end_date:
            end = datetime.utcnow()
            start = end - timedelta(days=30)
            start_date = start.strftime("%Y-%m-%d")
            end_date = end.strftime("%Y-%m-%d")
        
        start_date, end_date = self._validate_date_range(start_date, end_date, max_days=30)
        
        params = {
            "startDate": start_date,
            "endDate": end_date
        }
        
        return self._make_request(DONKIEndpoint.FLR, params)
    
    def get_coronal_mass_ejections(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> List[Dict]:
        """
        Get Coronal Mass Ejection data (CME)
        
        Args:
            start_date: Start date (YYYY-MM-DD), defaults to 30 days ago
            end_date: End date (YYYY-MM-DD), defaults to today
            
        Returns:
            List of CME events
        """
        if not start_date or not end_date:
            end = datetime.utcnow()
            start = end - timedelta(days=30)
            start_date = start.strftime("%Y-%m-%d")
            end_date = end.strftime("%Y-%m-%d")
        
        start_date, end_date = self._validate_date_range(start_date, end_date, max_days=30)
        
        params = {
            "startDate": start_date,
            "endDate": end_date
        }
        
        return self._make_request(DONKIEndpoint.CME, params)
    
    def get_geomagnetic_storms(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> List[Dict]:
        """
        Get Geomagnetic Storm data (GST)
        
        Args:
            start_date: Start date (YYYY-MM-DD), defaults to 30 days ago
            end_date: End date (YYYY-MM-DD), defaults to today
            
        Returns:
            List of geomagnetic storm events
        """
        if not start_date or not end_date:
            end = datetime.utcnow()
            start = end - timedelta(days=30)
            start_date = start.strftime("%Y-%m-%d")
            end_date = end.strftime("%Y-%m-%d")
        
        start_date, end_date = self._validate_date_range(start_date, end_date, max_days=30)
        
        params = {
            "startDate": start_date,
            "endDate": end_date
        }
        
        return self._make_request(DONKIEndpoint.GST, params)
    
    def get_solar_energetic_particles(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> List[Dict]:
        """
        Get Solar Energetic Particle data (SEP)
        
        Args:
            start_date: Start date (YYYY-MM-DD), defaults to 30 days ago
            end_date: End date (YYYY-MM-DD), defaults to today
            
        Returns:
            List of SEP events
        """
        if not start_date or not end_date:
            end = datetime.utcnow()
            start = end - timedelta(days=30)
            start_date = start.strftime("%Y-%m-%d")
            end_date = end.strftime("%Y-%m-%d")
        
        start_date, end_date = self._validate_date_range(start_date, end_date, max_days=30)
        
        params = {
            "startDate": start_date,
            "endDate": end_date
        }
        
        return self._make_request(DONKIEndpoint.SEP, params)
    
    def get_notifications(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        notification_type: str = "all"
    ) -> List[Dict]:
        """
        Get space weather notifications
        
        Args:
            start_date: Start date (YYYY-MM-DD), defaults to 7 days ago
            end_date: End date (YYYY-MM-DD), defaults to today
            notification_type: Type of notification (all, FLR, SEP, CME, IPS, MPC, GST, RBE, report)
            
        Returns:
            List of notifications
        """
        if not start_date or not end_date:
            end = datetime.utcnow()
            start = end - timedelta(days=7)
            start_date = start.strftime("%Y-%m-%d")
            end_date = end.strftime("%Y-%m-%d")
        
        start_date, end_date = self._validate_date_range(start_date, end_date, max_days=30)
        
        params = {
            "startDate": start_date,
            "endDate": end_date,
            "type": notification_type
        }
        
        return self._make_request(DONKIEndpoint.NOTIFICATIONS, params)
    
    def get_cme_analysis(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        most_accurate_only: bool = True,
        speed: Optional[int] = None,
        half_angle: Optional[int] = None,
        catalog: str = "ALL"
    ) -> List[Dict]:
        """
        Get CME Analysis data
        
        Args:
            start_date: Start date (YYYY-MM-DD), defaults to 30 days ago
            end_date: End date (YYYY-MM-DD), defaults to today
            most_accurate_only: Filter for most accurate entries only
            speed: Lower limit for speed (km/s)
            half_angle: Lower limit for half angle (degrees)
            catalog: Catalog type (ALL, SWRC_CATALOG, JANG_ET_AL_CATALOG)
            
        Returns:
            List of CME analysis events
        """
        if not start_date or not end_date:
            end = datetime.utcnow()
            start = end - timedelta(days=30)
            start_date = start.strftime("%Y-%m-%d")
            end_date = end.strftime("%Y-%m-%d")
        
        start_date, end_date = self._validate_date_range(start_date, end_date, max_days=30)
        
        params = {
            "startDate": start_date,
            "endDate": end_date,
            "mostAccurateOnly": str(most_accurate_only).lower(),
            "catalog": catalog
        }
        
        if speed is not None:
            params["speed"] = speed
        if half_angle is not None:
            params["halfAngle"] = half_angle
        
        return self._make_request(DONKIEndpoint.CME_ANALYSIS, params)


def _class_type_to_flux(class_type: Optional[str]) -> Optional[float]:
    """
    Convert a GOES flare class string (e.g. M5.1) into flux (W/m^2).
    """
    if not class_type:
        return None
    
    class_type = str(class_type).strip().upper()
    if not class_type:
        return None
    
    scale = {
        "X": 1e-4,
        "M": 1e-5,
        "C": 1e-6,
        "B": 1e-7,
        "A": 1e-8,
    }
    
    level = class_type[0]
    factor = scale.get(level)
    if not factor:
        return None
    
    try:
        magnitude = float(class_type[1:])
    except ValueError:
        return None
    
    return magnitude * factor


def extract_flare_energies(flare_data: List[Dict]) -> List[float]:
    """
    Extract peak flux values from solar flare data
    
    Args:
        flare_data: List of flare event dictionaries
        
    Returns:
        List of peak flux values (energies)
    """
    energies: List[float] = []
    for flare in flare_data:
        peak_flux = flare.get("peakTimeFlux", {})
        flux_value: Optional[float] = None
        
        if isinstance(peak_flux, dict):
            flux_value = peak_flux.get("flux")
        elif isinstance(peak_flux, (int, float)):
            flux_value = peak_flux
        
        if flux_value and flux_value > 0:
            energies.append(flux_value)
            continue
        
        derived_flux = _class_type_to_flux(flare.get("classType"))
        if derived_flux:
            energies.append(derived_flux)
    
    return energies

