import pandas as pd
import os

# -------------------------------
# STEP 1: Load merged dataset
# -------------------------------
file_path = r"D:/Data Science/EduPro_Project/data/merged_edupro_data.csv"
df = pd.read_csv(file_path)

print("✅ Dataset loaded successfully!")
print(df.head())

# -------------------------------
# STEP 2: Create CourseQualityTier
# -------------------------------
def classify_course_quality(rating):
    if rating >= 4.8:
        return "Top Rated"
    elif rating >= 4.5:
        return "Excellent"
    elif rating >= 4.0:
        return "Good"
    else:
        return "Average"

df["CourseQualityTier"] = df["Rating"].apply(classify_course_quality)

# -------------------------------
# STEP 3: Optional feature engineering
# -------------------------------
def classify_popularity(enrollment):
    if enrollment >= 400:
        return "High"
    elif enrollment >= 200:
        return "Medium"
    else:
        return "Low"

df["PopularityLevel"] = df["EnrollmentCount"].apply(classify_popularity)

# -------------------------------
# STEP 4: Save processed dataset
# -------------------------------
output_path = r"D:/Data Science/EduPro_Project/data/processed_edupro_data.csv"
df.to_csv(output_path, index=False)

print("\n✅ processed_edupro_data.csv created successfully!")
print("📁 Saved at:", output_path)
print("\nColumns:")
print(df.columns)
print("\nShape:", df.shape)