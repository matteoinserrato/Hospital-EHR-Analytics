import psycopg2
from faker import Faker
import random
from datetime import timedelta

fake = Faker()

conn = psycopg2.connect(
    host="localhost",
    database="hospital_db",
    user="postgres",
    password="Pluto?123",
    port="5432"
)

cur = conn.cursor()

print("Inserting patients...")

# -------------------------
# PATIENTS
# -------------------------
for _ in range(50):
    cur.execute("""
        INSERT INTO patients (first_name, last_name, date_of_birth, gender)
        VALUES (%s, %s, %s, %s)
    """, (
        fake.first_name(),
        fake.last_name(),
        fake.date_of_birth(minimum_age=0, maximum_age=90),
        random.choice(["Male", "Female"])
    ))

conn.commit()

print("Patients inserted.")

# -------------------------
# ADMISSIONS
# -------------------------
departments = ["Emergency", "Cardiology", "Orthopedics", "General Medicine", "ICU"]

cur.execute("SELECT patient_id FROM patients;")
patients = cur.fetchall()

print("Inserting admissions...")

for patient in patients:
    admission_date = fake.date_between(start_date="-2y", end_date="today")
    discharge_date = admission_date + timedelta(days=random.randint(1, 10))

    cur.execute("""
        INSERT INTO admissions (patient_id, admission_date, discharge_date, department, admission_type)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        patient[0],
        admission_date,
        discharge_date,
        random.choice(departments),
        random.choice(["Emergency", "Planned", "Transfer"])
    ))

conn.commit()


# -------------------------
# BED
# -------------------------
cur.execute("SELECT bed_id FROM beds;")
beds = cur.fetchall()  # returns a list of tuples like [(1,), (2,), (3,)]

print("Updating beds status...")

# 2. Loop through and update each specific bed by its ID
for _ in range(50):
      # Extracts the integer ID out of the tuple
    
    # Generate random values for each bed
    bed_department = random.choice(departments)
    bed_status = random.choice(["Occupied", "Available"])

    # Use UPDATE instead of INSERT to modify the existing rows
    cur.execute("""
        INSERT INTO beds (department, status)
        VALUES (%s, %s)
    """, (
        bed_department,
        bed_status
    ))

conn.commit()
print("Beds inserted.") 

cur.close()
conn.close()

print("Seed data generated successfully.")