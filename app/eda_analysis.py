import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# STEP 1: Load Dataset
# -------------------------------
file_path = r"D:\Data Science\EduPro_Project\data\merged_edupro_data.csv"
df = pd.read_csv(file_path)

# -------------------------------
# STEP 2: Basic Information
# -------------------------------
print("First 5 Rows:")
print(df.head())

print("\nShape of dataset:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe(include='all'))

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# -------------------------------
# STEP 3: Create output folder
# -------------------------------
output_path = r"D:\Data Science\EduPro_Project\outputs"
os.makedirs(output_path, exist_ok=True)

# -------------------------------
# STEP 4: Histogram - Enrollment Count
# -------------------------------
plt.figure(figsize=(8, 5))
sns.histplot(df['EnrollmentCount'], bins=20, kde=True)
plt.title("Distribution of Enrollment Count")
plt.xlabel("Enrollment Count")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(os.path.join(output_path, "enrollment_histogram.png"))
plt.show()

# -------------------------------
# STEP 5: Histogram - Price
# -------------------------------
plt.figure(figsize=(8, 5))
sns.histplot(df['Price'], bins=20, kde=True)
plt.title("Distribution of Course Price")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(os.path.join(output_path, "price_histogram.png"))
plt.show()

# -------------------------------
# STEP 6: Boxplot - Review Count
# -------------------------------
plt.figure(figsize=(8, 5))
sns.boxplot(x=df['ReviewCount'])
plt.title("Boxplot of Review Count")
plt.tight_layout()
plt.savefig(os.path.join(output_path, "review_boxplot.png"))
plt.show()

# -------------------------------
# STEP 7: Countplot - Course Category
# -------------------------------
plt.figure(figsize=(10, 5))
sns.countplot(x='Category', data=df)
plt.title("Course Category Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_path, "category_countplot.png"))
plt.show()

# -------------------------------
# STEP 8: Top 10 Courses by Enrollment
# -------------------------------
top_courses = df.groupby('CourseName')['EnrollmentCount'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_courses.values, y=top_courses.index)
plt.title("Top 10 Courses by Total Enrollment")
plt.xlabel("Total Enrollment")
plt.ylabel("Course Name")
plt.tight_layout()
plt.savefig(os.path.join(output_path, "top_courses.png"))
plt.show()

# -------------------------------
# STEP 9: Top 10 Teachers by Enrollment
# -------------------------------
top_teachers = df.groupby('TeacherName')['EnrollmentCount'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_teachers.values, y=top_teachers.index)
plt.title("Top 10 Teachers by Total Enrollment")
plt.xlabel("Total Enrollment")
plt.ylabel("Teacher Name")
plt.tight_layout()
plt.savefig(os.path.join(output_path, "top_teachers.png"))
plt.show()

# -------------------------------
# STEP 10: Correlation Heatmap
# -------------------------------
numeric_df = df.select_dtypes(include=[np.number])

plt.figure(figsize=(10, 6))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(os.path.join(output_path, "correlation_heatmap.png"))
plt.show()

print("\n✅ All EDA charts generated successfully!")
print("📁 Saved in folder:", output_path)