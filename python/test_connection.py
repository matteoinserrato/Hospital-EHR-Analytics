import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="hospital_db",
        user="postgres",
        password="Pluto?123",
        port="5432"
    )

    cur = conn.cursor()
    cur.execute("SELECT current_database();")
    result = cur.fetchone()

    print("Connected to:", result[0])

    cur.close()
    conn.close()

except Exception as e:
    print("Connection failed:")
    print(e)