import requests

api="e3c73d2f7304113be6054b30f520f194"
city="Moscow"
url = f'https://api.openweathermap.org/data/2.5/weather?q={city}+&units=metric&lang=ru&appid={api}'
repost=requests.get(url)
print(f"Погода сегодня в {city} -> {repost.json()['main']['temp']}")
