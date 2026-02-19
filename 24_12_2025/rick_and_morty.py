import requests
url="https://rickandmortyapi.com/api"
character_url=url+'/character'
response=requests.get(character_url)

import pprint
print(response.json()['results'][1]['image'])
pprint.pprint(response.json()['results'])


