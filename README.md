# Spearfishing Time

https://isitspearfishingtime.kjames.xyz

This project now provides a lightweight web dashboard that fetches
marine and weather conditions for Kaikoura, New Zealand. It uses
Open-Meteo for swell and wind, MetService's local forecast, a
Cawthron Eye satellite snapshot (via NASA GIBS), and embeds a Windy live map. Each data
source contributes to a simple rating out of 100, and the site
shows the overall score alongside the raw data.

## To run locally

Install requirements:

```
pip install -r requirements.txt
```

Start the web server:

```
python app.py
```

The site will be available on http://localhost:5001. Set the `PORT`
environment variable if you want to bind to a different port.
