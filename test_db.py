import sqlite3


query = '''
    SELECT DISTINCT u.name, p.title, c.body
    FROM users u
    JOIN posts p ON u.id = p.userId
    JOIN comments c ON p.id = c.postId
    LIMIT 10;
    '''


# Проверка БД на выполнении запроса
def check_db():
    try: 
        conn = sqlite3.connect('data/placeholder.db')
        cursor = conn.cursor()
        cursor.execute(query)
        res = cursor.fetchall()

        for row in res:
            print(*row, sep=' | ')
            print('-' * 80)
        conn.close()
        
    except Exception as e:
        print(f'Ошибка при проверке БД: {e}')


if __name__ == '__main__':
    check_db()
