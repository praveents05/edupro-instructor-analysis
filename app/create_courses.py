import pandas as pd
import random

course_names = [
    "Python Basics", "Advanced Python", "Java Fundamentals", "SQL for Beginners",
    "Data Science Essentials", "Machine Learning Intro", "Web Development",
    "Power BI Analytics", "Excel for Data Analysis", "Statistics Basics",
    "Deep Learning", "NLP Fundamentals", "Cloud Computing", "Cyber Security",
    "Artificial Intelligence", "Pandas Mastery", "NumPy Essentials", "Data Visualization",
    "Tableau Basics", "Big Data Analytics"
]

categories = ["Programming", "Analytics", "Database", "AI", "Visualization"]

courses = []

for i in range(1, 21):
    courses.append({
        "CourseID": f"C{i:03}",
        "CourseName": course_names[i-1],
        "Category": random.choice(categories),
        "Price": random.randint(999, 4999),
        "DurationHours": random.randint(10, 60)
    })

df = pd.DataFrame(courses)

output_path = r"D:\Data Science\EduPro_Project\data\courses.csv"
df.to_csv(output_path, index=False)

print("✅ courses.csv created successfully!")
print(df.head())