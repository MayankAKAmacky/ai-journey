import requests

# We need coordinates to get weather data
latitude = 28.70   # delhi latitude
longitude = 77.10   # delhi longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()


print(data)

#lets extract the current temperature from this data

data.keys()

data["current_units"]["temperature_2m"]
data["current"]["temperature_2m"]

print(f"Current temperature in Delhi: {data['current']['temperature_2m']}{data['current_units']['temperature_2m']}")

# lets make a function out of it

def get_current_temperature(get_latitude , get_longitude, place):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={get_latitude}&longitude={get_longitude}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    return f"Current temperature in {place}: {data['current']['temperature_2m']}{data['current_units']['temperature_2m']}"


paris_temp = get_current_temperature(48.85, 2.35, "Paris")


london_temp = get_current_temperature(51.50, -0.12, "London")


tokyo_temp = get_current_temperature(35.68, 139.69, "Tokyo")

print(paris_temp)
print(london_temp)
print(tokyo_temp)

