import requests

def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1}
    response =  requests.get(url, params= params, timeout= 10)
    response.raise_for_status()
    data = response.json()

    if data.get("results"):
        geo_data = data["results"][0]
        return geo_data["name"], geo_data["latitude"], geo_data["longitude"]

    else:
        raise ValueError(f"City '{city}' not found.")

def get_weather_update(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
        "timezone": "auto",
    }
    response = requests.get(url, params= params, timeout= 10)
    response.raise_for_status()
    data = response.json()

    if "current" in data:
        weather_data = data["current"]
        return weather_data["temperature_2m"], weather_data["wind_speed_10m"], weather_data["relative_humidity_2m"]
    else:
        raise ValueError("Weather data not available.")

def main():
    city = input("Enter the city name : \n")
    try:
       name, latitude, longitude =   get_coordinates(city)
       print(f"City  : {name}\n Latitude : {latitude}\n Longitude : {longitude}\n")
       temperature, wind_speed , relative_humidity = get_weather_update(latitude, longitude)
       print(f"Temperature_2m : {temperature}\n Wind speed 10m : {wind_speed} \n Relative humidity : {relative_humidity}\n")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()


