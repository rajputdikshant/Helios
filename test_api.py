"""
Simple test script for Helios-Watch API
Run this after starting the server to test the endpoints
"""

import requests
import time
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_trigger_analysis():
    """Test triggering an analysis"""
    print("Triggering solar flare analysis...")
    response = requests.post(f"{BASE_URL}/trigger-analysis?date_range=last_7_days")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    return response.json()

def test_status():
    """Test status endpoint"""
    print("Checking analysis status...")
    response = requests.get(f"{BASE_URL}/status")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}\n")
    return data

def test_raw_data():
    """Test raw data endpoint"""
    print("Fetching raw solar flare data...")
    response = requests.get(f"{BASE_URL}/raw-data?days=7")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Count: {data.get('count', 0)} flares")
    if data.get('data'):
        print(f"First flare: {json.dumps(data['data'][0], indent=2)}\n")
    return data

if __name__ == "__main__":
    print("=" * 50)
    print("Helios-Watch API Test Suite")
    print("=" * 50)
    print()
    
    # Test health
    test_health()
    
    # Test raw data (fast, no AI needed)
    test_raw_data()
    
    # Test triggering analysis
    result = test_trigger_analysis()
    
    if result.get("status") == "Analysis started":
        print("Waiting 60 seconds for agents to complete analysis...")
        print("(This is normal - AI agents take time to process)")
        print()
        
        # Poll status every 10 seconds
        for i in range(6):
            time.sleep(10)
            print(f"Checking status... (attempt {i+1}/6)")
            status = test_status()
            
            if status.get("status") == "completed":
                print("✅ Analysis completed successfully!")
                break
            elif status.get("status") == "error":
                print("❌ Analysis encountered an error")
                break
        else:
            print("⏳ Analysis still in progress. Check again later with:")
            print(f"   curl {BASE_URL}/status")

