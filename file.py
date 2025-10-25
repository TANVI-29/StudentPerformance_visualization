import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 50 students
male_names = ['Aarav','Rahul','Ankit','Krishna','Rohan','Karan','Aditya','Vishal','Ritesh','Siddharth']
female_names = ['Tanvi','Priya','Riya','Neha','Megha','Pooja','Ananya','Isha','Sanya','Kavya']
subjects = ['Mathematics','Science','English','History']
exam_types = ['Unit Test','Midterm']

students = []

for i in range(50):
    if i % 2 == 0:
        name = random.choice(male_names)
        gender = 'Male'
    else:
        name = random.choice(female_names)
        gender = 'Female'
    student_id = f"S{i+1:03d}"
    previous_grade = round(random.uniform(50,100),2)
    attendance = round(random.uniform(60,100),2)
    study_hours = round(random.uniform(1,6),2)
    
    for subject in subjects:
        for exam in exam_types:
            marks = round(random.uniform(50,100),2)
           
            students.append([student_id, name, gender, attendance, study_hours, previous_grade, subject, exam, marks])

df = pd.DataFrame(students, columns=['student_id','name','gender','attendance','study_hours','previous_grade','subject','exam_type','marks'])

# Save to CSV
df.to_csv('student_scores.csv', index=False)
print("CSV generated successfully!")
