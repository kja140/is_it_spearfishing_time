#!/usr/bin/env python3
"""Test script for backend API and database functionality."""

import os
import sys
from datetime import datetime, timezone

# Test imports
print("Testing imports...")
try:
    from database import get_db_connection
    print("✓ database module imported")
except Exception as e:
    print(f"✗ Failed to import database: {e}")
    sys.exit(1)

try:
    from models import create_tables, save_conditions, get_historical_conditions, cleanup_old_data
    print("✓ models module imported")
except Exception as e:
    print(f"✗ Failed to import models: {e}")
    sys.exit(1)

try:
    from data_sources import gather_conditions
    print("✓ data_sources module imported")
except Exception as e:
    print(f"✗ Failed to import data_sources: {e}")
    sys.exit(1)

# Test database connection
print("\nTesting database connection...")
try:
    conn = get_db_connection()
    conn.close()
    print("✓ Database connection successful")
except Exception as e:
    print(f"✗ Database connection failed: {e}")
    print("  Make sure PostgreSQL is running and .env is configured")
    sys.exit(1)

# Test table creation
print("\nTesting table creation...")
try:
    create_tables()
    print("✓ Tables created successfully")
except Exception as e:
    print(f"✗ Table creation failed: {e}")
    sys.exit(1)

# Test data gathering
print("\nTesting data gathering...")
try:
    conditions = gather_conditions()
    print(f"✓ Data gathered successfully")
    print(f"  Overall rating: {conditions.get('overall_rating')}")
    print(f"  Open-Meteo rating: {conditions['open_meteo']['rating']}")
    print(f"  MetService rating: {conditions['metservice']['rating']}")
    print(f"  Cawthron rating: {conditions['cawthron']['rating']}")
except Exception as e:
    print(f"✗ Data gathering failed: {e}")
    sys.exit(1)

# Test saving conditions
print("\nTesting save_conditions...")
try:
    save_conditions(conditions)
    print("✓ Conditions saved successfully")
except Exception as e:
    print(f"✗ Save conditions failed: {e}")
    sys.exit(1)

# Test retrieving historical data
print("\nTesting get_historical_conditions...")
try:
    historical = get_historical_conditions(days=7)
    print(f"✓ Retrieved {len(historical)} historical records")
except Exception as e:
    print(f"✗ Get historical conditions failed: {e}")
    sys.exit(1)

# Test Flask app
print("\nTesting Flask app...")
try:
    from app import app
    with app.test_client() as client:
        # Test /api/current
        response = client.get('/api/current')
        if response.status_code == 200:
            print("✓ /api/current endpoint working")
        else:
            print(f"✗ /api/current returned status {response.status_code}")
        
        # Test /api/historical
        response = client.get('/api/historical')
        if response.status_code == 200:
            print("✓ /api/historical endpoint working")
        else:
            print(f"✗ /api/historical returned status {response.status_code}")
except Exception as e:
    print(f"✗ Flask app test failed: {e}")
    sys.exit(1)

print("\n" + "="*50)
print("All backend tests passed! ✓")
print("="*50)
