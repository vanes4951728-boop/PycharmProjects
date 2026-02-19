import requests
url="https://petstore.swagger.io/v2"
response=requests.get(f'{url}/pet/10')

print(response.json()['name'])

api_key='8q9UkUJhR00INdE2tKr4IxONSZBenBdJ88LDBn9x'
url_nasa="https://api.nasa.gov"
params={
    "api_key":api_key,
    "date":"2020-03-11"
}
response_nasa=requests.get(f'{url}/planetary/apod',params=params)
print(response_nasa.status_code)