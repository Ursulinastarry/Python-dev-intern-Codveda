import requests

# API endpoint (no key required)
url = "https://wttr.in/Nairobi?format=j1"

try:
    response = requests.get(url)

    # Check if request was successful
    if response.status_code == 200:
        data = response.json()

        # Extract useful info
        location = "Nairobi"
        current = data["current_condition"][0]

        temperature = current["temp_C"]
        weather_desc = current["weatherDesc"][0]["value"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]

        # Display nicely
        print(f"Weather in {location}")
        print("-" * 30)
        print(f"Temperature: {temperature}°C")
        print(f"Condition: {weather_desc}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} km/h")

    else:
        print(f"Error: Received status code {response.status_code}")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)