CREATE_USERS_TABLE = '''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        username TEXT,
        email TEXT,
        phone TEXT,
        website TEXT,
        address_street TEXT,
        address_suite TEXT,
        address_city TEXT,
        address_zipcode TEXT,
        address_geo_lat TEXT,
        address_geo_lng TEXT,
        company_name TEXT,
        company_catchPhrase TEXT,
        company_bs TEXT
    )
'''

CREATE_POSTS_TABLE = '''
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY,
        userId INTEGER,
        title TEXT,
        body TEXT,
        FOREIGN KEY (userId) REFERENCES users (id)
    )
'''

CREATE_COMMENTS_TABLE = '''
    CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY,
        postId INTEGER,
        name TEXT,
        email TEXT,
        body TEXT,
        FOREIGN KEY (postId) REFERENCES posts (id)
    )
'''
