import sqlite3


def init_db():

    conn = sqlite3.connect("cases.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cases (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        date TEXT,
        time TEXT,

        image_path TEXT,

        cars INTEGER,
        bikes INTEGER,
        trucks INTEGER,
        buses INTEGER,
        persons INTEGER

    )
    """)

    conn.commit()
    conn.close()


def save_case(result, date, time, image_path):

    conn = sqlite3.connect("cases.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO cases
    (date, time, image_path, cars, bikes, trucks, buses, persons)

    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        date,
        time,
        image_path,

        result["cars"],
        result["bikes"],
        result["trucks"],
        result["buses"],
        result["persons"]

    ))

    conn.commit()
    conn.close()


def get_all_cases():

    conn = sqlite3.connect("cases.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM cases
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows