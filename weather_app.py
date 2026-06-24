import requests


#  SYSTEM API ROUTING CORE


def get_city_coordinates(city_name):
    """
    Looks up a city name using a free geocoding API to find its latitude and longitude.
    Returns a dictionary with lat, lon, and full name, or None if not found.
    """
    # Open-Meteo's free geocoding URL
    GEO_URL = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
    
    try:
        # Send a GET request to find the city
        response = requests.get(GEO_URL, timeout=10)
        
        # Check if the web request was successful (Status Code 200)
        if response.status_code == 200:
            data = response.json()
            
            # If the API returned results, extract the location coordinates
            if "results" in data and len(data["results"]) > 0:
                location = data["results"][0]
                return {
                    "lat": location["latitude"],
                    "lon": location["longitude"],
                    "name": location["name"],
                    "country": location.get("country", "Unknown")
                }
        return None
    except requests.exceptions.RequestException:
        # Gracefully handle network dropouts
        return None

def fetch_weather_data(lat, lon):
    """
    Fetches real-time weather metrics using coordinate pairs.
    """
    # Public API endpoint configuring current data metrics (Celsius, Relative Humidity)
    WEATHER_URL = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,is_day,weather_code"
    
    try:
        response = requests.get(WEATHER_URL, timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except requests.exceptions.RequestException:
        return None

def interpret_weather_code(code):
    """
    Maps WMO Weather Codes to human-readable strings.
    """
    # Simple mapping dictionary for standard condition codes
    weather_codes = {
        0: "Clear sky ☀️",
        1: "Mainly clear 🌤️", 2: "Partly cloudy ⛅", 3: "Overcast ☁️",
        45: "Foggy 🌫️", 48: "Depositing rime fog 🌫️",
        51: "Light drizzle 🌧️", 53: "Moderate drizzle 🌧️", 55: "Dense drizzle 🌧️",
        61: "Slight rain 🌧️", 63: "Moderate rain 🌧️", 65: "Heavy rain 🌧️",
        71: "Slight snow ❄️", 73: "Moderate snow ❄️", 75: "Heavy snow ❄️",
        80: "Slight rain showers 🌦️", 81: "Moderate rain showers 🌦️", 82: "Violent rain showers ⛈️",
        95: "Thunderstorm 🌩️"
    }
    return weather_codes.get(code, "Unknown Conditions 🌍")



#  INTERFACE RUNNER LOOP


def main():
    print("⚡ Welcome to the ScholarOps Real-Time Weather CLI Tool")
    print("🌐 Connected to Open-Meteo Public API Framework (No Auth Required)\n")
    
    while True:
        city = input("Enter a city name to check weather (or type 'exit' to quit): ").strip()
        
        if city.lower() == 'exit':
            print("🚀 Closing connection channels. Happy coding!")
            break
            
        if not city:
            print("❌ Input Rejection: City name cannot be left blank.")
            continue
            
        print(f"🔍 Locating coordinates for '{city}'...")
        geo_data = get_city_coordinates(city)
        
        if not geo_data:
            # ✅ Graceful handling of invalid city names or network issues
            print(f"❌ System Error: Could not find a city matching '{city}'. Please check spelling or internet connection.\n")
            continue
            
        print(f"🌡️ Fetching environmental metrics for {geo_data['name']}, {geo_data['country']}...")
        weather_json = fetch_weather_data(geo_data['lat'], geo_data['lon'])
        
        if not weather_json or "current" not in weather_json:
            print("❌ API Error: Failed to retrieve weather metrics from the web server.\n")
            continue
            
        # ✅ Parsing JSON response items cleanly
        current_metrics = weather_json["current"]
        temp = current_metrics["temperature_2m"]
        humidity = current_metrics["relative_humidity_2m"]
        condition_code = current_metrics["weather_code"]
        condition_text = interpret_weather_code(condition_code)
        
        # Displaying details neatly in the terminal
        print("\n" + "="*45)
        print(f"📍 CURRENT WEATHER: {geo_data['name'].upper()}, {geo_data['country'].upper()}")
        print("="*45)
        print(f"🌡️ Temperature : {temp}°C")
        print(f"💧 Humidity    : {humidity}%")
        print(f"✨ Condition   : {condition_text}")
        print("="*45 + "\n")

if __name__ == "__main__":
    main()