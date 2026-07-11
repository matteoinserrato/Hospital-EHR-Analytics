import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="hospital_db",
    user="postgres",
    password="Pluto?123",
    port="5432"
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS patients (
    patient_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    date_of_birth DATE,
    gender VARCHAR(10)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS admissions (
    admission_id SERIAL PRIMARY KEY,
    patient_id INT REFERENCES patients(patient_id),
    admission_date DATE,
    discharge_date DATE,
    department VARCHAR(50),
    admission_type VARCHAR(50)
);
""")

cur.execute("""CREATE TABLE IF NOT EXISTS beds (
    bed_id SERIAL PRIMARY KEY,
    department VARCHAR(50),
    status  VARCHAR(50)
);
""")

conn.commit()

cur.close()
conn.close()

print("Tables created successfully")