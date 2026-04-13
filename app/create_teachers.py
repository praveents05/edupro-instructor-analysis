import pandas as pd
import random
import os

teacher_names = [
    "Arun Kumar", "Priya Sharma", "Vikram Singh", "Sneha Iyer", "Ravi Teja",
    "Meena Krishnan", "Karthik Raj", "Divya Nair", "Suresh Babu", "Anitha Devi",
    "Rahul Verma", "Pooja Patel", "Ajay Das", "Neha Joshi", "Santhosh Kumar",
    "Lakshmi Priya", "Manoj Kumar", "Keerthana", "Harish Kumar", "Nandhini"
]

teachers = []

for i in range(1, 21):
    teachers.append({
        "TeacherID": f"T{i:03}",
        "TeacherName": teacher_names[i-1],
        "Experience": random.randint(1, 15),
        "Rating": round(random.uniform(3.5, 5.0), 1),
        "Specialization": random.choice(["Python", "Java", "SQL", "Data Science", "Machine Learning"])
    })

df = pd.DataFrame(teachers)

output_path = r"D:\Data Science\EduPro_Project\data\teachers.csv"
df.to_csv(output_path, index=False)

print("✅ teachers.csv created successfully!")
print(df.head())