import pandas as pd
import os

base_path = r"D:\Data Science\EduPro_Project\data"

teachers = pd.read_csv(os.path.join(base_path, "teachers.csv"))
courses = pd.read_csv(os.path.join(base_path, "courses.csv"))
transactions = pd.read_csv(os.path.join(base_path, "transactions.csv"))

merged_df = pd.merge(transactions, courses, on="CourseID", how="left")
merged_df = pd.merge(merged_df, teachers, on="TeacherID", how="left")

output_file = os.path.join(base_path, "merged_edupro_data.csv")
merged_df.to_csv(output_file, index=False)

print("✅ merged_edupro_data.csv created successfully!")
print(merged_df.head())
print("Shape:", merged_df.shape)