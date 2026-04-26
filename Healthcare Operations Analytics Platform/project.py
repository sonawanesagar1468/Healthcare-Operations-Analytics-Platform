# ==========================================
# HEALTHCARE OPERATIONS ANALYTICS PLATFORM
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------
# LOAD DATA
# ------------------------------------------------
df = pd.read_csv("hospital_data.csv")

# Fix column names
df.columns = df.columns.str.strip()

print("\nColumns Loaded:")
print(df.columns)

# ------------------------------------------------
# DATA CLEANING
# ------------------------------------------------

# Convert dates
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])

# Length of Stay
df["Length_of_Stay"] = (
    df["Discharge Date"] - df["Date of Admission"]
).dt.days

# Age Groups
def age_group(age):
    if age < 18:
        return "Child"
    elif age < 45:
        return "Adult"
    else:
        return "Senior"

df["Age Group"] = df["Age"].apply(age_group)

# ------------------------------------------------
# KPI REPORT
# ------------------------------------------------
print("\n===== HOSPITAL KPI REPORT =====")

print("Total Patients:", len(df))
print("Average Stay:", round(df["Length_of_Stay"].mean(),2))
print("Average Billing Amount:", round(df["Billing Amount"].mean(),2))

# ------------------------------------------------
# DOCTOR PERFORMANCE
# ------------------------------------------------
doctor_perf = df.groupby("Doctor").agg({
    "Name":"count",
    "Billing Amount":"mean",
    "Length_of_Stay":"mean"
}).sort_values(by="Name",ascending=False)

print("\nDoctor Performance")
print(doctor_perf)

# ------------------------------------------------
# MEDICAL CONDITION ANALYSIS
# ------------------------------------------------
condition_analysis = df["Medical Condition"].value_counts()

print("\nMedical Condition Distribution")
print(condition_analysis)

# ------------------------------------------------
# INSURANCE PROVIDER ANALYSIS
# ------------------------------------------------
insurance_analysis = df.groupby("Insurance Provider")["Billing Amount"].mean()

print("\nInsurance Billing Analysis")
print(insurance_analysis)

# ------------------------------------------------
# VISUALIZATIONS
# ------------------------------------------------

# Patients by Medical Condition
plt.figure()
df["Medical Condition"].value_counts().plot(kind="bar")
plt.title("Patients by Medical Condition")
plt.xticks(rotation=45)
plt.show()

# Admission Type Distribution
plt.figure()
df["Admission Type"].value_counts().plot(kind="pie",autopct="%1.1f%%")
plt.title("Admission Type Distribution")
plt.show()

# Billing Amount by Doctor
plt.figure()
df.boxplot(column="Billing Amount",by="Doctor")
plt.xticks(rotation=45)
plt.title("Billing Amount by Doctor")
plt.show()

# Length of Stay Distribution
plt.figure()
df["Length_of_Stay"].hist(bins=20)
plt.title("Length of Stay Distribution")
plt.xlabel("Days")
plt.show()

# ------------------------------------------------
# ROOM UTILIZATION
# ------------------------------------------------
print("\nTop Used Rooms")
print(df["Room Number"].value_counts().head(10))

# ------------------------------------------------
# BUSINESS INSIGHTS
# ------------------------------------------------
print("\n===== BUSINESS INSIGHTS =====")

print("Most Common Medical Condition:",
      df["Medical Condition"].value_counts().idxmax())

print("Doctor Handling Most Patients:",
      df["Doctor"].value_counts().idxmax())

print("Highest Billing Insurance Provider:",
      df.groupby("Insurance Provider")["Billing Amount"].mean().idxmax())

print("\n✅ Healthcare Operations Analytics Completed Successfully")