import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("students.csv")

# Optional check
print(df.head())

# Average marks
print("Average Marks:", df["marks"].mean())

# Top scorer
max_marks = df["marks"].max()
top_scorers = df[df["marks"] == max_marks]
print("Top scorer(s):\n", top_scorers)

# Least scorer
min_marks = df["marks"].min()
least_scorer = df[df["marks"] == min_marks]
print("Least scorer(s):\n", least_scorer)

# Color logic
colors = []
for mark in df["marks"]:
    if mark == max_marks:
        colors.append("green")
    elif mark == min_marks:
        colors.append("red")
    else:
        colors.append("blue")

# Bar chart
bars = plt.bar(df["name"], df["marks"], color=colors)
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")

# Add labels on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        str(height),
        ha='center',
        va='bottom'
    )

plt.show()