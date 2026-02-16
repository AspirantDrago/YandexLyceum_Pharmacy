import sys
import io

from PIL import Image
import requests

from apikeys import API_KEY_GEOCODER, API_KEY_STATIC, API_KEY_PPO
from utils import get_coords
from biz_snippet import SnippetBiz
from distance import lonlat_distance

API_URL_STATIC = 'https://static-maps.yandex.ru/v1'
API_URL_GEOCODER = 'https://geocode-maps.yandex.ru/1.x'
API_URL_PPO = 'https://search-maps.yandex.ru/v1/'

address = ' '.join(sys.argv[1:])


def error_handle(response_obj: requests.Response, code: int) -> None:
    print(response_obj.url, file=sys.stderr)
    print(f'ERROR: {response_obj.status_code} {response_obj.reason}', file=sys.stderr)
    sys.exit(code)


#################### Получаем координаты #############################
response = requests.get(API_URL_GEOCODER, params={
    'apikey': API_KEY_GEOCODER,
    'geocode': address,
    'format': 'json',
    'results': 1
})
if not response:
    error_handle(response, 101)
json_data = response.json()['response']
geo_obj = json_data['GeoObjectCollection']['featureMember'][0]['GeoObject']
coords = get_coords(geo_obj)
######################## ПОИСК АПТЕКИ ##############################
response = requests.get(API_URL_PPO, params={
    "apikey": API_KEY_PPO,
    "text": "аптека",
    "lang": "ru_RU",
    "ll": '{},{}'.format(coords.longitude, coords.latitude),
    "type": "biz"
})
if not response:
    error_handle(response, 103)
organization = response.json()["features"][0]
point = organization["geometry"]["coordinates"]

snippet = SnippetBiz.from_api(organization)
snippet.distance = lonlat_distance(
    (coords.longitude, coords.latitude),
    point
)
print(snippet)

######################## Получаем карту ##############################
response = requests.get(API_URL_STATIC, params={
    'apikey': API_KEY_STATIC,
    'pt': '~'.join([
        '{},{},pm2al'.format(coords.longitude, coords.latitude),
        '{},{},pm2bl'.format(*point),
    ])
})
if not response:
    error_handle(response, 102)
stream = io.BytesIO(response.content)
im = Image.open(stream)
im.show()
