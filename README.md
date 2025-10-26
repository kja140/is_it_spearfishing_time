# Kaikoura Spearfishing Dashboard

https://isitspearfishingtime.kjames.xyz

This project now provides a lightweight web dashboard that fetches
marine and weather conditions for Kaikoura, New Zealand. It uses
Open-Meteo for swell and wind, MetService's local forecast, a
Cawthron Eye satellite snapshot (via NASA GIBS), and embeds a Windy live map. Each data
source contributes to a simple rating out of 100, and the site
shows the overall score alongside the raw data.

## To run locally

- **Real-time Conditions**: Marine and weather data from Open-Meteo, MetService, and NASA GIBS
- **Overall Rating**: Combined 0-100 score from all data sources
- **Historical Trends**: 7-day charts for rating, wave height, wind speed, and temperature
- **Auto-refresh**: Dashboard updates every 6 hours
- **Responsive Design**: Mobile-first design that works on all devices
- **Live Wind Map**: Embedded Windy.com interactive map

## Architecture

- **Backend**: Flask API with PostgreSQL database
- **Frontend**: SvelteKit with Tailwind CSS and Chart.js
- **Data Sources**: Open-Meteo, MetService, NASA GIBS, Windy.com

## Setup

### Prerequisites

- Python 3.8+
- Node.js 18+
- PostgreSQL 12+

### 1. Database Setup

Create a PostgreSQL database:

```bash
createdb spearfishing
```

Copy the example environment file and configure your database:

```bash
cp .env.example .env
```

Edit `.env` with your database credentials:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=spearfishing
DB_USER=postgres
DB_PASSWORD=your_password_here
PORT=5001
```

### 2. Backend Setup

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Initialize the database:

```bash
python models.py
```

Test the backend (optional):

```bash
python test_backend.py
```

### 3. Frontend Setup

Navigate to the frontend directory and install dependencies:

```bash
cd frontend
npm install
```

### 4. Development

Run the backend (from project root):

```bash
python app.py
```

In a separate terminal, run the frontend dev server:

```bash
cd frontend
npm run dev
```

The dashboard will be available at:
- Frontend dev server: http://localhost:5173
- Backend API: http://localhost:5001

### 5. Production Build

Build the frontend:

```bash
cd frontend
npm run build
```

Start the Flask server (it will automatically serve the built frontend):

```bash
python app.py
```

The production site will be available at http://localhost:5001

## API Endpoints

- `GET /api/current` - Current conditions from all data sources
- `GET /api/historical` - Historical data for the last 7 days

## Data Storage

- Conditions are automatically saved to PostgreSQL every 6 hours
- Historical data is retained for 14 days
- Data cleanup runs automatically with each save

## Configuration

### Environment Variables

- `DB_HOST` - PostgreSQL host (default: localhost)
- `DB_PORT` - PostgreSQL port (default: 5432)
- `DB_NAME` - Database name (default: spearfishing)
- `DB_USER` - Database user (default: postgres)
- `DB_PASSWORD` - Database password
- `PORT` - Flask server port (default: 5001)

### Frontend Environment

Create `frontend/.env` for development:

```
VITE_API_URL=http://localhost:5001
```

## License

See LICENSE file for details.
