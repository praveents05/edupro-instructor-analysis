import pandas as pd
import random

transactions = []

for i in range(1, 301):
    transactions.append({
        "TransactionID": f"TR{i:04}",
        "CourseID": f"C{random.randint(1, 20):03}",
        "TeacherID": f"T{random.randint(1, 20):03}",
        "EnrollmentCount": random.randint(20, 500),
        "ReviewCount": random.randint(10, 400)
    })

df = pd.DataFrame(transactions)

output_path = r"D:\Data Science\EduPro_Project\data\transactions.csv"
df.to_csv(output_path, index=False)

print("✅ transactions.csv created successfully!")
print(df.head())