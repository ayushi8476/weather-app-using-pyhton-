import requests

def get_weather(city):
    try:
        api_key = "f00c38e0279b7bc85480c3fe775d518c"  # Your API key
        api_url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,   # correct parameter
            "units": "metric"   # Celsius
        }

        response = requests.get(api_url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            weather = data["weather"][0]["description"]
            print(f"🌍 Weather in {city}: {weather}, 🌡️ {temp}°C")
        else:
            print("❌ City not found. Please try again!")

    except requests.exceptions.RequestException:
        print("⚠️ Network error! Please check your internet connection.")

# Main program
city_name = input("Enter the city name: ")
get_weather(city_name)
