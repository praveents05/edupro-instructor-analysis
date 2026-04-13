import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# PAGE CONFIG
# -------------------------------

st.set_page_config(page_title="EduPro Dashboard", layout="wide")

st.title("🎓 EduPro Instructor & Course Quality Dashboard")

# -------------------------------
# LOAD DATA
# -------------------------------

df = pd.read_csv(r"D:/Data Science/EduPro_Project/data/merged_edupro_data.csv")

# Create target again (for safety)
def classify_course_quality(rating):
    if rating >= 4.5:
        return "High"
    elif rating >= 4.0:
        return "Medium"
    else:
        return "Low"

df["CourseQualityTier"] = df["Rating"].apply(classify_course_quality)

# -------------------------------
# SIDEBAR FILTERS
# -------------------------------

st.sidebar.header("🔍 Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

specialization_filter = st.sidebar.multiselect(
    "Select Specialization",
    options=df["Specialization"].unique(),
    default=df["Specialization"].unique()
)

# Apply filters
filtered_df = df[
    (df["Category"].isin(category_filter)) &
    (df["Specialization"].isin(specialization_filter))
]

# -------------------------------
# KPI SECTION
# -------------------------------

st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Courses", len(filtered_df))
col2.metric("Average Rating", round(filtered_df["Rating"].mean(), 2))
col3.metric("Total Enrollments", int(filtered_df["EnrollmentCount"].sum()))

# -------------------------------
# COURSE QUALITY DISTRIBUTION
# -------------------------------

st.subheader("📈 Course Quality Distribution")

fig1, ax1 = plt.subplots()
sns.countplot(data=filtered_df, x="CourseQualityTier", ax=ax1)
st.pyplot(fig1)

# -------------------------------
# EXPERIENCE VS RATING
# -------------------------------

st.subheader("📉 Experience vs Rating")

fig2, ax2 = plt.subplots()
sns.scatterplot(
    data=filtered_df,
    x="Experience",
    y="Rating",
    hue="CourseQualityTier",
    ax=ax2
)
st.pyplot(fig2)

# -------------------------------
# TOP INSTRUCTORS
# -------------------------------

st.subheader("🏆 Top Instructors")

top_instructors = (
    filtered_df.groupby("TeacherName")["Rating"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

st.dataframe(top_instructors)

# -------------------------------
# FEATURE RELATION HEATMAP
# -------------------------------

st.subheader("🔥 Correlation Heatmap")

numeric_df = filtered_df[[
    "EnrollmentCount",
    "ReviewCount",
    "Price",
    "DurationHours",
    "Experience",
    "Rating"
]]

fig3, ax3 = plt.subplots(figsize=(8,5))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax3)

st.pyplot(fig3)

# -------------------------------
# RAW DATA VIEW
# -------------------------------

st.subheader("📄 View Dataset")

st.dataframe(filtered_df)