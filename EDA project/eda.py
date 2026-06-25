import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("data.csv")

# Show data
print("Dataset:\n", data)

# Basic info
print("\nInfo:")
print(data.info())

# Describe data
print("\nStatistics:")
print(data.describe())

# Check missing values
print("\nMissing Values:\n", data.isnull().sum())

# Average marks
avg_marks = data["Marks"].mean()
print("\nAverage Marks:", avg_marks)

# Group by Gender
group = data.groupby("Gender")["Marks"].mean()
print("\nAverage Marks by Gender:\n", group)

# Plot 1: Marks distribution
plt.figure()
sns.histplot(data["Marks"], bins=5)
plt.title("Marks Distribution")
plt.show()

# Plot 2: Gender vs Marks
plt.figure()
sns.barplot(x="Gender", y="Marks", data=data)
plt.title("Marks by Gender")
plt.show()