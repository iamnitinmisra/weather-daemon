#!/usr/bin/env python3
import requests
import time
import logging

# ---------------------------
# CONFIGURATION
# ---------------------------
OPENWEATHER_API_KEY = "YOUR_OWM_API_KEY"
CITY_ID = "YOUR_CITY_ID"  # Or use lat/lon (see below)
TEMP_THRESHOLD = 90  # Fahrenheit
CHECK_INTERVAL = 300  # seconds (300 = 5 minutes)

IFTTT_EVENT = "temp_hot"
IFTTT_KEY = "YOUR_IFTTT_WEBHOOK_KEY"

# ---------------------------
# LOGGING
# ---------------------------
logging.basicConfig(
    filename="/var/log/weather_daemon.log",
    level=logging.INFO,
    format="%(asctime)s — %(message)s"
)

def get_temperature_f():
    url = f"https://api.openweathermap.org/data/2.5/weather?id={CITY_ID}&appid={OPENWEATHER_API_KEY}&units=imperial"

    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        return data["main"]["temp"]
    except Exception as e:
        logging.error(f"OpenWeather error: {e}")
        return None

def trigger_ifttt(temp):
    url = f"https://maker.ifttt.com/trigger/{IFTTT_EVENT}/with/key/{IFTTT_KEY}"
    try:
        requests.post(url, json={"value1": temp}, timeout=10)
        logging.info(f"IFTTT triggered at {temp}°F")
    except Exception as e:
        logging.error(f"IFTTT error: {e}")

def main():
    logging.info("Weather daemon started.")
    while True:
        temp = get_temperature_f()
        if temp is not None:
            logging.info(f"Current temperature: {temp}°F")

            if temp >= TEMP_THRESHOLD:
                trigger_ifttt(temp)

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
