import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# LOAD DATASET
# -------------------------------

df = pd.read_csv(r"D:/Data Science/EduPro_Project/data/merged_edupro_data.csv")

print("Dataset loaded successfully!\n")
print(df.head())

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

print("\nTarget variable created!\n")
print(df[["Rating", "CourseQualityTier"]].head())

# -------------------------------
# SELECT FEATURES (NO DATA LEAKAGE)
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

print("\nSelected Features:\n", X.head())
print("\nTarget:\n", y.head())

# -------------------------------
# ENCODE CATEGORICAL DATA
# -------------------------------

label_encoders = {}
categorical_cols = ["Category", "Specialization"]

for col in categorical_cols:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    label_encoders[col] = le

# Encode target
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

print("\nCategorical encoding completed!\n")

# -------------------------------
# TRAIN-TEST SPLIT
# -------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Train-Test Split Done!")
print("X_train:", X_train.shape)
print("X_test :", X_test.shape)

# -------------------------------
# TRAIN MODEL
# -------------------------------

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

print("\n✅ Model trained successfully!")

# -------------------------------
# PREDICTION
# -------------------------------

y_pred = model.predict(X_test)

print("\nPredictions vs Actual:")
print("Predicted:", y_pred[:10])
print("Actual   :", y_test[:10])

# -------------------------------
# ACCURACY
# -------------------------------

accuracy = accuracy_score(y_test, y_pred)
print("\n🎯 Model Accuracy:", round(accuracy * 100, 2), "%")

# -------------------------------
# CONFUSION MATRIX
# -------------------------------

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:\n", cm)

plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()

# -------------------------------
# CLASSIFICATION REPORT
# -------------------------------

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# -------------------------------
# FEATURE IMPORTANCE
# -------------------------------

importance = model.feature_importances_

feature_importance_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance": importance
}).sort_values(by="Importance", ascending=False)

print("\nFeature Importance:\n")
print(feature_importance_df)

# Plot Feature Importance

plt.figure(figsize=(8,5))
sns.barplot(data=feature_importance_df, x="Importance", y="Feature")

plt.title("Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Features")

plt.show()