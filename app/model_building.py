import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# -------------------------------
# LOAD MERGED DATASET
# -------------------------------

df = pd.read_csv(r"D:/Data Science/EduPro_Project/data/merged_edupro_data.csv")

print("Dataset loaded successfully!\n")
print(df.head())

print("\nDataset Columns:")
print(df.columns)

# -------------------------------
# CREATE TARGET VARIABLE
# -------------------------------

def classify_course_quality(rating):
    if rating >= 4.5:
        return "High"
    elif rating >= 4.0:
        return "Medium"
    else:
        return "Low"

df["CourseQualityTier"] = df["Rating"].apply(classify_course_quality)

print("\nCourseQualityTier created successfully!\n")
print(df[["Rating", "CourseQualityTier"]].head())

print("\nCourse Quality Tier Distribution:")
print(df["CourseQualityTier"].value_counts())

# -------------------------------
# SELECT FEATURES AND TARGET
# -------------------------------

features = [
    "EnrollmentCount",
    "ReviewCount",
    "Category",
    "Price",
    "DurationHours",
    "Experience",
    "Specialization"
]

X = df[features].copy()
y = df["CourseQualityTier"]

print("\nSelected Features:\n")
print(X.head())

print("\nTarget Variable:\n")
print(y.head())

# -------------------------------
# ENCODE CATEGORICAL COLUMNS
# -------------------------------

label_encoders = {}

categorical_columns = ["Category", "Specialization"]

for col in categorical_columns:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    label_encoders[col] = le

# Encode target variable
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

print("\nCategorical columns encoded successfully!\n")
print(X.head())
print("\nEncoded target values:\n", y[:5])

# -------------------------------
# FINAL SHAPE
# -------------------------------

print("\nFinal Feature Shape:", X.shape)
print("Final Target Shape:", y.shape)

# -------------------------------
# SAVE PROCESSED DATA
# -------------------------------

processed_df = X.copy()
processed_df["CourseQualityTier"] = y

processed_df.to_csv("processed_edupro_data.csv", index=False)

print("\nprocessed_edupro_data.csv saved successfully!")