import requests
import pandas as pd
import os
import sqlite3
import ast
import time
from schemas import *


# URL для API
BASE_URL = 'https://jsonplaceholder.typicode.com'

# Проверка подключения к API
def check_connect():
    response = requests.get(BASE_URL)
    if response.status_code == 200: print('Connection successful!')
    else: print(f'Соединения нет.. Код ошибки: {response.status_code}')

# Загрузка ресурсов и сохранение их в формате CSV
def fetch_save(resource):
    print(f'Загрузка {resource}..')

    try:
        responce = requests.get(f'{BASE_URL}/{resource}', timeout=20)

        if responce.status_code == 200:
            data = responce.json()
            df = pd.DataFrame(data)
            df.to_csv(f'data/{resource}.csv', index=False)
            print(f'{resource} успешно сохранено в data')
        else:
            print(f'Загрузить {resource} не удалось.. Статус код: {responce.status_code}')

    # except requests.exceptions.Timeout:
    #     print(f'Timeout при загрузке {resource}')
    except Exception as e:
        print(f'Ошибка при загрузке {resource}: {e}')
        exit()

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
        print('users успешно транформированы и сохранены')
    
    except Exception as e:
        print(f'Ошибка при трансформации users: {e}')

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
    conn = sqlite3.connect('data/placeholder.db')
    cursor = conn.cursor()
    files_dict = {
        'users': 'users_transformed.csv',
        'posts': 'posts.csv',
        'comments': 'comments.csv'
    }

    try:
        for table, file in files_dict.items():
            cursor.execute(f'DELETE FROM {table}')
            df = pd.read_csv(f'data/{file}')
            df.to_sql(table, conn, if_exists='append', index=False)
        
        print('Данные успешно загружены в базу')
    
    except Exception as e:
        print(f'Ошибка при загрузке данных в БД: {e}')
    
    conn.close()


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
