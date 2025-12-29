from flask import Flask, render_template, request, jsonify
import requests
import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)

app = Flask(__name__)

# Print debug info
print("\n" + "="*50)
print(f"Starting Weather Chatbot")
print(f"Python Version: {sys.version}")
print(f"Current Working Directory: {os.getcwd()}")
print("Using Open-Meteo Weather API (no API key required)")
print("="*50 + "\n")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_weather", methods=["POST"])
def get_weather():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"reply": "Error: No data received in the request."})
            
        city = data.get("city")
        if not city or not city.strip():
            return jsonify({"reply": "Please enter a valid city name."})
            
        city = city.strip()
        print(f"\n=== New Request ===")
        print(f"City: {city}")

        # First, get the latitude and longitude for the city using Open-Meteo's geocoding
        geocoding_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        
        try:
            # Get coordinates first
            response = requests.get(geocoding_url, timeout=10)
            response.raise_for_status()
            location_data = response.json()
            
            if not location_data.get('results'):
                return jsonify({"reply": f"City '{city}' not found. Please check the spelling and try again. ❌"})
            
            location = location_data['results'][0]
            lat = location['latitude']
            lon = location['longitude']
            city_name = location.get('name', city)
            country = location.get('country', '')
            
            # Now get the weather data
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&temperature_unit=celsius&windspeed_unit=ms&timezone=auto"
            
            response = requests.get(weather_url, timeout=10)
            response.raise_for_status()
            weather_data = response.json()
            
            current = weather_data.get('current_weather', {})
            temperature = current.get('temperature', 'N/A')
            wind_speed = current.get('windspeed', 'N/A')
            weather_code = current.get('weathercode', 0)
            
            # Weather code to description mapping
            weather_descriptions = {
                0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
                45: "Foggy", 48: "Depositing rime fog", 51: "Light drizzle",
                53: "Moderate drizzle", 55: "Dense drizzle", 56: "Light freezing drizzle",
                57: "Dense freezing drizzle", 61: "Slight rain", 63: "Moderate rain",
                65: "Heavy rain", 66: "Light freezing rain", 67: "Heavy freezing rain",
                71: "Slight snow fall", 73: "Moderate snow fall", 75: "Heavy snow fall",
                77: "Snow grains", 80: "Slight rain showers", 81: "Moderate rain showers",
                82: "Violent rain showers", 85: "Slight snow showers",
                86: "Heavy snow showers", 95: "Thunderstorm",
                96: "Thunderstorm with slight hail", 99: "Thunderstorm with heavy hail"
            }
            
            description = weather_descriptions.get(weather_code, "Unknown weather condition")
            
            reply = (
                f"🌍 Weather in {city_name}, {country}\n"
                f"🌡 Temperature: {temperature}°C\n"
                f"☁ Condition: {description}\n"
                f"🌬 Wind: {wind_speed} m/s"
            )

            return jsonify({"reply": reply})
            
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err}")
            return jsonify({
                "reply": f"Weather service error. Please try again later. (HTTP {http_err.response.status_code if hasattr(http_err, 'response') else 'Unknown'})"
            })
            
        except requests.exceptions.RequestException as req_err:
            print(f"Request error occurred: {req_err}")
            return jsonify({
                "reply": "Error connecting to weather service. Please check your internet connection."
            })
            
        except Exception as e:
            print(f"Unexpected error: {e}")
            return jsonify({
                "reply": "An unexpected error occurred. Please try again later."
            })
            
    except Exception as e:
        print(f"Error processing request: {e}")
        return jsonify({
            "reply": "An error occurred while processing your request. Please try again."
        })

if __name__ == "__main__":
    app.run(debug=True)
