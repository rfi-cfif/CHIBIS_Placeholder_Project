import sqlite3


# Проверка БД на выполнении запроса
def check_db():
    try: 
        conn = sqlite3.connect('data/placeholder.db')
        cursor = conn.cursor()

        query = '''
        SELECT DISTINCT u.name, p.title, c.body
        FROM users u
        JOIN posts p ON u.id = p.userId
        JOIN comments c ON p.id = c.postId
        LIMIT 10;
        '''
        
        cursor.execute(query)
        res = cursor.fetchall()

        print(f"{'Имя':<12} | {'Пост':<30} | {'Коммент'}")
        print('_' * 90)
        for name, post, comm in res:
            print(f"{name:<12} | {post[:30]:<30} | {comm[:25]}")
        
        conn.close()
        
    except Exception as e:
        print(f'Ошибка при проверке БД: {e}')


if __name__ == '__main__':
    check_db()
