"""Database models and migration script for conditions history."""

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


if __name__ == "__main__":
    create_tables()
