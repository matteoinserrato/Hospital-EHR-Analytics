-- ======================================================
-- HOSPITAL ANALYTICS PROJECT
-- Reporting Layer (Views)
-- ======================================================


----------------------------------------------------------
-- 1. Department Workload
----------------------------------------------------------

DROP VIEW IF EXISTS vw_department_workload;

CREATE VIEW vw_department_workload AS
SELECT
    department,
    COUNT(*) AS total_admissions
FROM admissions
GROUP BY department;



----------------------------------------------------------
-- 2. Monthly Admissions
----------------------------------------------------------

DROP VIEW IF EXISTS vw_monthly_admissions;

CREATE VIEW vw_monthly_admissions AS
SELECT
    DATE_TRUNC('month', admission_date) AS month,
    COUNT(*) AS total_admissions
FROM admissions
GROUP BY DATE_TRUNC('month', admission_date)
ORDER BY month;



----------------------------------------------------------
-- 3. Admission Types
----------------------------------------------------------

DROP VIEW IF EXISTS vw_admission_types;

CREATE VIEW vw_admission_types AS
SELECT
    admission_type,
    COUNT(*) AS total_admissions
FROM admissions
GROUP BY admission_type;



----------------------------------------------------------
-- 4. Average Length of Stay
----------------------------------------------------------

DROP VIEW IF EXISTS vw_length_of_stay;

CREATE VIEW vw_length_of_stay AS
SELECT
    ROUND(AVG(discharge_date - admission_date),2) AS average_length_of_stay_days
FROM admissions;



----------------------------------------------------------
-- 5. Gender Distribution
----------------------------------------------------------

DROP VIEW IF EXISTS vw_gender_distribution;

CREATE VIEW vw_gender_distribution AS
SELECT
    gender,
    COUNT(*) AS total_patients
FROM patients
GROUP BY gender;



----------------------------------------------------------
-- 6. Department Average Length of Stay
----------------------------------------------------------

DROP VIEW IF EXISTS vw_department_los;

CREATE VIEW vw_department_los AS
SELECT
    department,
    ROUND(AVG(discharge_date - admission_date),2) AS average_length_of_stay_days
FROM admissions
GROUP BY department;



----------------------------------------------------------
-- 7. Daily Admissions
----------------------------------------------------------

DROP VIEW IF EXISTS vw_daily_admissions;

CREATE VIEW vw_daily_admissions AS
SELECT
    admission_date,
    COUNT(*) AS admissions
FROM admissions
GROUP BY admission_date
ORDER BY admission_date;



----------------------------------------------------------
-- 8. Current Admissions
----------------------------------------------------------

DROP VIEW IF EXISTS vw_current_inpatients;

CREATE VIEW vw_current_inpatients AS
SELECT
    COUNT(*) AS current_inpatients
FROM admissions
WHERE discharge_date >= CURRENT_DATE;


SELECT * FROM vw_department_workload;

SELECT * FROM vw_monthly_admissions;

SELECT * FROM vw_admission_types;

SELECT * FROM vw_length_of_stay;

SELECT * FROM vw_gender_distribution;

SELECT * FROM vw_department_los;

SELECT * FROM vw_daily_admissions;

SELECT * FROM vw_current_inpatients;


SELECT COUNT(*) FROM patients;
