"""Utilities for gathering spearfishing conditions."""

from datetime import datetime, timedelta, timezone
import io
import os
import requests
from PIL import Image

# Constants for Kaikoura location
LAT = -42.4
LON = 173.7
TIMEZONE = "Pacific/Auckland"

# NASA GIBS configuration for Kaikoura snapshot (replacement for Cawthron Eye)
GIBS_WMS_BASE = "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi"
GIBS_LAYER = "MODIS_Terra_CorrectedReflectance_TrueColor"
# BBOX order for EPSG:4326 in WMS 1.3.0 is lat_min, lon_min, lat_max, lon_max
GIBS_BBOX = (-43.2, 172.5, -41.4, 175.0)
GIBS_SIZE = (768, 768)
GIBS_LOOKBACK_DAYS = 4

# External embeds
WINDY_EMBED_URL = (
    "https://embed.windy.com/embed2.html"
    f"?lat={LAT}&lon={LON}&detailLat={LAT}&detailLon={LON}"
    "&zoom=8&level=surface&overlay=wind&product=ecmwf"
    "&menu=&message=true&marker=true&calendar=now&pressure=&type=map&location=coordinates"
)


def fetch_json(url: str):
    """Fetch JSON from a URL."""
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as exc:
        print(f"Failed to fetch {url}: {exc}")
        return None


def fetch_image(url: str, *, expect_image: bool = True):
    """Fetch image bytes from a URL."""
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        if expect_image:
            content_type = resp.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"Unexpected content type for {url}: {content_type}")
                return None
        return resp.content
    except Exception as exc:
        print(f"Failed to fetch image {url}: {exc}")
        return None


def compute_image_rating(data):
    """Basic rating based on average brightness of image bytes."""
    if not data:
        return 0
    try:
        img = Image.open(io.BytesIO(data)).convert("L")  # grayscale
        pixels = list(img.getdata())
        avg = sum(pixels) / len(pixels)
        if avg > 150:
            return 90
        if avg > 80:
            return 70
        return 40
    except Exception:
        return 0


def build_gibs_url(day):
    """Construct a NASA GIBS WMS URL for the given date."""
    bbox = ",".join(str(value) for value in GIBS_BBOX)
    width, height = GIBS_SIZE
    return (
        f"{GIBS_WMS_BASE}"
        "?SERVICE=WMS"
        "&REQUEST=GetMap"
        "&VERSION=1.3.0"
        f"&LAYERS={GIBS_LAYER}"
        "&CRS=EPSG:4326"
        f"&BBOX={bbox}"
        f"&WIDTH={width}"
        f"&HEIGHT={height}"
        "&FORMAT=image/jpeg"
        f"&TIME={day.isoformat()}"
    )


def fetch_cawthron_snapshot():
    """Fetch the latest available Kaikoura snapshot from NASA GIBS."""
    today = datetime.now(timezone.utc).date()
    for offset in range(GIBS_LOOKBACK_DAYS + 1):
        candidate = today - timedelta(days=offset)
        url = build_gibs_url(candidate)
        data = fetch_image(url)
        if data:
            return data, url, candidate
    return None, None, None


def get_marine_conditions():
    """Retrieve wave and wind data from Open-Meteo."""
    marine_url = (
        "https://marine-api.open-meteo.com/v1/marine"
        f"?latitude={LAT}&longitude={LON}"
        "&hourly=wave_height,wave_direction,wave_period"
        "&daily=wave_height_max"
        f"&timezone={TIMEZONE}"
    )
    marine = fetch_json(marine_url)

    weather_url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={LAT}&longitude={LON}"
        "&hourly=temperature_2m,wind_speed_10m,precipitation_probability"
        f"&timezone={TIMEZONE}"
    )
    weather = fetch_json(weather_url)
    return marine, weather


def get_metservice_forecast():
    """Retrieve local forecast JSON from MetService."""
    url = "https://www.metservice.com/publicData/localForecastKaikoura"
    return fetch_json(url)


def compute_metservice_rating(forecast):
    """Assign rating based on MetService forecast text."""
    if not forecast or "days" not in forecast:
        return 0, ["No MetService data"]
    text = forecast["days"][0].get("forecastWord", "").lower()
    rating = 60
    if any(k in text for k in ["rain", "shower"]):
        rating = 30
    elif any(k in text for k in ["fine", "clear", "sunny"]):
        rating = 90
    elif "cloud" in text:
        rating = 60
    return rating, [forecast["days"][0].get("forecast", "")] if text else []


def compute_openmeteo_rating(marine, weather):
    """Return rating (0-100) from Open-Meteo data and reasons."""
    if not marine or not weather:
        return 0, ["Open-Meteo data unavailable"]
    rating = 100
    reasons = []
    try:
        wave_height = marine["daily"]["wave_height_max"][0]
        if wave_height > 1.0:
            rating -= 40
            reasons.append(f"Swell {wave_height} m")

        wind_speed = weather["hourly"]["wind_speed_10m"][0]
        if wind_speed > 7.7:
            rating -= 30
            reasons.append(f"Wind {wind_speed} m/s")

        precip = weather["hourly"]["precipitation_probability"][0]
        if precip > 50:
            rating -= 30
            reasons.append("Chance of rain")
    except Exception as exc:
        rating = 0
        reasons.append(f"Failed to parse data: {exc}")

    rating = max(0, rating)
    return rating, reasons

def should_save_conditions():
    """Check if 6 hours have passed since last save."""
    last_save_file = "/tmp/spearfishing_last_save.txt"
    
    if not os.path.exists(last_save_file):
        return True
    
    try:
        with open(last_save_file, "r") as f:
            last_save_str = f.read().strip()
            last_save = datetime.fromisoformat(last_save_str)
            time_diff = datetime.now(timezone.utc) - last_save
            return time_diff >= timedelta(hours=6)
    except Exception:
        return True


def update_last_save_time():
    """Update the last save timestamp."""
    last_save_file = "/tmp/spearfishing_last_save.txt"
    with open(last_save_file, "w") as f:
        f.write(datetime.now(timezone.utc).isoformat())


def gather_conditions():
    """Collect external data and return context for rendering."""
    marine, weather = get_marine_conditions()
    open_rating, open_reasons = compute_openmeteo_rating(marine, weather)
    forecast = get_metservice_forecast()
    met_rating, met_reasons = compute_metservice_rating(forecast)

    image_data, image_url, image_date = fetch_cawthron_snapshot()
    cam_rating = compute_image_rating(image_data)

    ratings = [value for value in [open_rating, met_rating, cam_rating] if value]
    overall_rating = round(sum(ratings) / len(ratings)) if ratings else None

    marine_summary = {}
    weather_summary = {}
    if marine:
        daily = marine.get("daily", {})
        hourly = marine.get("hourly", {})
        marine_summary = {
            "wave_height_max": (daily.get("wave_height_max") or [None])[0],
            "wave_period": (hourly.get("wave_period") or [None])[0],
            "wave_direction": (hourly.get("wave_direction") or [None])[0],
        }
    if weather:
        hourly = weather.get("hourly", {})
        wind_speed = (hourly.get("wind_speed_10m") or [None])[0]
        weather_summary = {
            "temperature": (hourly.get("temperature_2m") or [None])[0],
            "wind_speed_ms": wind_speed,
            "wind_speed_knots": wind_speed * 1.94384 if wind_speed is not None else None,
            "precipitation_probability": (hourly.get("precipitation_probability") or [None])[0],
        }

    metservice_summary = {}
    if forecast and "days" in forecast and forecast["days"]:
        today = forecast["days"][0]
        metservice_summary = {
            "headline": today.get("forecastWord"),
            "details": today.get("forecast"),
            "min_temp": today.get("min"),
            "max_temp": today.get("max"),
        }

    errors = []
    if not marine or not weather:
        errors.append("Marine and weather data from Open-Meteo are currently unavailable.")
    if not forecast:
        errors.append("MetService forecast could not be retrieved.")
    if not image_data:
        errors.append("Cawthron Eye satellite snapshot is currently unavailable.")

    conditions = {
        "updated_at": datetime.now(timezone.utc).astimezone(),
        "overall_rating": overall_rating,
        "open_meteo": {
            "rating": open_rating,
            "reasons": open_reasons,
            "marine": marine_summary,
            "weather": weather_summary,
        },
        "metservice": {
            "rating": met_rating,
            "reasons": met_reasons,
            "summary": metservice_summary,
        },
        "cawthron": {
            "rating": cam_rating,
            "image_url": image_url,
            "image_date": image_date,
        },
        "windy_embed_url": WINDY_EMBED_URL,
        "errors": errors,
    }
    
    # Save to database every 6 hours
    if should_save_conditions():
        try:
            from models import save_conditions, cleanup_old_data
            save_conditions(conditions)
            cleanup_old_data(days=14)
            update_last_save_time()
        except Exception as e:
            print(f"Failed to save conditions to database: {e}")
    
    return conditions
