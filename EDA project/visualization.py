import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Data Visualization Project by Nida Mahek")

# Load data
data = pd.read_csv("data.csv")

# Set style
sns.set(style="whitegrid")

# 1. Bar Chart (Marks by Name)
plt.figure()
plt.bar(data["Name"], data["Marks"])
plt.title("Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 2. Pie Chart (Gender Distribution)
plt.figure()
data["Gender"].value_counts().plot.pie(autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()

# 3. Line Chart (Marks trend)
plt.figure()
plt.plot(data["Name"], data["Marks"], marker='o')
plt.title("Marks Trend")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 4. Heatmap (Correlation)
plt.figure()
sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()