import requests


def get_weather(city_name):
    """
    Fetches weather data from wttr.in API and returns a structured dictionary.
    Returns None if the request fails or the city is not found.
    """
    city_name = (city_name or '').strip()
    if not city_name:
        return None

    url = f"https://wttr.in/{city_name.replace(' ', '+')}?format=j1"

    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return None

        data = response.json()
        current = data.get('current_condition', [{}])[0]
        nearest_area = data.get('nearest_area', [{}])[0]

        weather_desc = current.get('weatherDesc', [{'value': 'Unknown'}])[0].get('value', 'Unknown')
        region = nearest_area.get('region', [{'value': 'Unknown'}])[0].get('value', 'Unknown')
        country = nearest_area.get('country', [{'value': 'Unknown'}])[0].get('value', 'Unknown')

        return {
            'temp_c': int(current.get('temp_C', 0)),
            'temp_f': int(current.get('temp_F', 0)),
            'feels_like_c': int(current.get('FeelsLikeC', current.get('temp_C', 0))),
            'humidity': current.get('humidity', 'N/A'),
            'wind_speed': current.get('windspeedKmph', 'N/A'),
            'wind_direction': current.get('winddir16Point', 'N/A'),
            'desc': weather_desc,
            'region': region,
            'country': country,
        }
    except Exception:
        return None
