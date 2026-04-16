import requests
import pandas as pd
import time

# URL для API
BASE_URL = 'https://jsonplaceholder.typicode.com'

# Проверка подключения к API
def check_connect():
    response = requests.get(BASE_URL)
    if response.status_code == 200: print('Connection successful!')
    else: print(f'Connection failed with status code: {response.status_code}')

# Загрузка ресурсов и сохранение их в формате CSV
def fetch_save(resource):
    print(f'Загрузка {resource}...')

    try:
        responce = requests.get(f'{BASE_URL}/{resource}', timeout=10)

        if responce.status_code == 200:
            data = responce.json()
            df = pd.DataFrame(data)
            df.to_csv(f'data/{resource}.csv', index=False)
            print(f'{resource} успешно сохранено в data')
        else:
            print(f'Загрузить {resource} не удалось.. Статус код: {responce.status_code}')

    except requests.exceptions.Timeout:
        print(f'Timeout при загрузке {resource}')

if __name__ == '__main__':
    # Список ресурсов
    resource_list = ['users', 'posts', 'comments']

    for res in resource_list:
        fetch_save(res)
        time.sleep(1)
