import psycopg2


def getConnection():
    conn = psycopg2.connect(
        host="localhost",
        database="assignment_db",
        user="postgres",
        password="yourpassword",
        port=5432
    )
    return conn


def table(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            course VARCHAR(100)
        )
    """)
    conn.commit()
    cur.close()
    print("table created")


def insert_data(conn):
    cur = conn.cursor()

    students = [
        ("Alice Johnson", 22, "Python Programming"),
        ("Bob Smith", 25, "Data Science"),
        ("Carol White", 21, "Web Development"),
        ("David Lee", 23, "Machine Learning")
    ]

    for s in students:
        cur.execute("INSERT INTO students (name, age, course) VALUES (%s, %s, %s)", s)

    conn.commit()
    cur.close()
    print("data inserted")


def retrieve_data(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    print("\nID   Name                 Age  Course")
    print("-" * 50)
    for r in rows:
        print(r[0], " ", r[1], " ", r[2], " ", r[3])

    cur.close()


conn = getConnection()
table(conn)
insert_data(conn)
retrieve_data(conn)
conn.close()
