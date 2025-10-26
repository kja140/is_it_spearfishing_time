"""Database models and migration script for conditions history."""

from datetime import datetime, timedelta, timezone
from database import get_db_connection


def create_tables():
    """Initialize the conditions_history table in PostgreSQL."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conditions_history (
            id SERIAL PRIMARY KEY,
            timestamp TIMESTAMPTZ NOT NULL,
            overall_rating INTEGER,
            open_meteo_rating INTEGER,
            metservice_rating INTEGER,
            cawthron_rating INTEGER,
            wave_height_max FLOAT,
            wave_period FLOAT,
            wave_direction FLOAT,
            wind_speed_knots FLOAT,
            air_temperature FLOAT,
            precipitation_probability INTEGER,
            min_temp INTEGER,
            max_temp INTEGER,
            created_at TIMESTAMPTZ DEFAULT NOW()
        );
    """)
    
    # Create index on timestamp for faster queries
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_conditions_timestamp 
        ON conditions_history(timestamp DESC);
    """)
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Database tables created successfully.")


def save_conditions(conditions_data):
    """Save current conditions to the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Extract data from conditions_data dictionary
    timestamp = conditions_data.get("updated_at", datetime.now(timezone.utc))
    overall_rating = conditions_data.get("overall_rating")
    
    open_meteo = conditions_data.get("open_meteo", {})
    open_meteo_rating = open_meteo.get("rating")
    marine = open_meteo.get("marine", {})
    weather = open_meteo.get("weather", {})
    
    metservice = conditions_data.get("metservice", {})
    metservice_rating = metservice.get("rating")
    metservice_summary = metservice.get("summary", {})
    
    cawthron = conditions_data.get("cawthron", {})
    cawthron_rating = cawthron.get("rating")
    
    cursor.execute("""
        INSERT INTO conditions_history (
            timestamp, overall_rating, open_meteo_rating, metservice_rating,
            cawthron_rating, wave_height_max, wave_period, wave_direction,
            wind_speed_knots, air_temperature, precipitation_probability,
            min_temp, max_temp
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        timestamp,
        overall_rating,
        open_meteo_rating,
        metservice_rating,
        cawthron_rating,
        marine.get("wave_height_max"),
        marine.get("wave_period"),
        marine.get("wave_direction"),
        weather.get("wind_speed_knots"),
        weather.get("temperature"),
        weather.get("precipitation_probability"),
        metservice_summary.get("min_temp"),
        metservice_summary.get("max_temp")
    ))
    
    conn.commit()
    cursor.close()
    conn.close()


def get_historical_conditions(days=7):
    """Retrieve historical conditions from the database for the specified number of days."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)
    
    cursor.execute("""
        SELECT 
            timestamp, overall_rating, open_meteo_rating, metservice_rating,
            cawthron_rating, wave_height_max, wave_period, wave_direction,
            wind_speed_knots, air_temperature, precipitation_probability,
            min_temp, max_temp, created_at
        FROM conditions_history
        WHERE timestamp >= %s
        ORDER BY timestamp ASC
    """, (cutoff_date,))
    
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return results


def cleanup_old_data(days=14):
    """Delete conditions data older than the specified number of days."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)
    
    cursor.execute("""
        DELETE FROM conditions_history
        WHERE timestamp < %s
    """, (cutoff_date,))
    
    deleted_count = cursor.rowcount
    conn.commit()
    cursor.close()
    conn.close()
    
    return deleted_count


if __name__ == "__main__":
    create_tables()
