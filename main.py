import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import pandas as pd
import os
import time
import ast
import sqlite3
from schemas import *


# URL для API
BASE_URL = 'https://jsonplaceholder.typicode.com'


# Проверка подключения к API
def check_connect():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        print('Успешное соединение с API')
    else:
        print(f'Соединения нет.. Код ошибки: {response.status_code}')


# Настройка сессии с ретраями
def get_session():
    session = requests.Session()
    retries = Retry(
        total=5, 
        backoff_factor=1, 
        status_forcelist=[500, 502, 503, 504])

    session.mount('https://', HTTPAdapter(max_retries=retries))
    return session


# Загрузка данных батчами
def fetch_batch(url):
    batch_size = 100
    all_data = []
    start = 0
    session = get_session()

    while True:
        params = {'_start': start, '_limit': batch_size}
        try:
            response = session.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            if not data:
                break

            all_data += data
            start += batch_size
            time.sleep(0.5)
        
        except Exception as e:
            print(f'Ошибка при загрузке батча: {e}')
            break
    
    return all_data


# Загрузка ресурсов и сохранение их в формате CSV
def fetch_save(resource):
    print(f'Загрузка {resource}..')

    try:
        url = f'{BASE_URL}/{resource}'
        data = fetch_batch(url)

        if data:
            df = pd.DataFrame(data)
            df.to_csv(f'data/{resource}.csv', index=False)
            print(f'{resource} успешно сохранено в data ({len(df)} строк)')
        else:
            print(f'Загрузить {resource} не удалось..')

    except Exception as e:
        print(f'Ошибка при загрузке {resource}: {e}')
        return


# Трансформация данных пользователей: распаковка полей address и company
def transform_users():
    try:
        df = pd.read_csv('data/users.csv')
        df['address'] = df['address'].apply(ast.literal_eval)
        df['company'] = df['company'].apply(ast.literal_eval)

        address = pd.json_normalize(df['address'], sep='_')
        address.columns = [f'address_{col}' for col in address.columns]

        company = pd.json_normalize(df['company'], sep='_')
        company.columns = [f'company_{col}' for col in company.columns]

        df_res = pd.concat([
            df.drop(['address', 'company'], axis=1),
            address,
            company
        ], axis=1)

        df_res.to_csv('data/users_transformed.csv', index=False)
        print('users успешно транформирован и сохранён')
    
    except Exception as e:
        print(f'Ошибка при трансформации users: {e}')
        return


# Создание БД, если нет, и открытие соединения
def init_db():
    conn = sqlite3.connect('data/placeholder.db')
    cursor = conn.cursor()

    cursor.execute(CREATE_USERS_TABLE)
    cursor.execute(CREATE_POSTS_TABLE)
    cursor.execute(CREATE_COMMENTS_TABLE)

    conn.commit()
    conn.close()
    print('База данных placeholder и таблицы созданы')


# Загрузка данных из CSV в БД
def load_to_db():
    try:
        conn = sqlite3.connect('data/placeholder.db')
        cursor = conn.cursor()
        files_dict = {
            'users': 'users_transformed.csv',
            'posts': 'posts.csv',
            'comments': 'comments.csv'}

        for table, file in files_dict.items():
            cursor.execute(f'DELETE FROM {table}')
            df = pd.read_csv(f'data/{file}')
            df.to_sql(table, conn, if_exists='append', index=False)
        
        print('Данные успешно загружены в базу')
        conn.close()
    
    except Exception as e:
        print(f'Ошибка при загрузке данных в БД: {e}')
        return


if __name__ == '__main__':
    check_connect()
    os.makedirs('data', exist_ok=True)
    resource_list = ['users', 'posts', 'comments']

    for res in resource_list:
        fetch_save(res)
        time.sleep(1)

    transform_users()
    init_db()
    load_to_db()
