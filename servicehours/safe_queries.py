"""Parameterized SQL builders. Values never interpolated into SQL text."""
import os
def db_password():
    pw=os.environ.get("SERVICEHOURS_DB_PASSWORD")
    if not pw: raise RuntimeError("SERVICEHOURS_DB_PASSWORD is not set")
    return pw
def select_students_by_name(name):
    return ("SELECT id, name, grade FROM students WHERE name = %s",(name,))
def insert_hours(student_id,hours,date,activity):
    return ("INSERT INTO service_hours (student_id, hours, date, activity) VALUES (%s, %s, %s, %s)",(student_id,hours,date,activity))
def delete_hours(student_id,activity=None):
    if activity is None:
        return ("DELETE FROM service_hours WHERE student_id = %s",(student_id,))
    return ("DELETE FROM service_hours WHERE student_id = %s AND activity = %s",(student_id,activity))
def total_hours(student_id):
    return ("SELECT COALESCE(SUM(hours), 0) FROM service_hours WHERE student_id = %s",(student_id,))
