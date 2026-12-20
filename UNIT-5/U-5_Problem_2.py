# Piyush_Kumar_10965_Unit:5_5.2

import pandas as pd
import matplotlib.pyplot as plt

# 1. Create student dataset
data = {
    "Name": ["Aman", "Rahul", "Priya", "Riya", "Karan",
             "Neha", "Arjun", "Simran", "Rohit", "Anjali",
             "Vikas", "Sneha", "Amit", "Pooja", "Raj",
             "Meena", "Varun", "Kavya", "Aditya", "Isha"],
    "Python": [85, 70, 90, 65, 55, 88, 76, 92, 60, 78,
               82, 95, 45, 72, 68, 89, 75, 80, 58, 94],
    "Java": [80, 75, 95, 60, 50, 85, 70, 90, 65, 80,
             78, 92, 40, 75, 72, 88, 68, 85, 55, 96],
    "Maths": [90, 65, 85, 70, 60, 92, 80, 88, 55, 75,
              85, 90, 50, 78, 65, 95, 72, 82, 60, 98],
    "Science": [75, 80, 92, 55, 65, 90, 85, 95, 70, 82,
                76, 88, 48, 68, 74, 91, 80, 77, 62, 93],
    "English": [88, 72, 90, 68, 58, 85, 78, 92, 62, 80,
                84, 95, 45, 70, 75, 89, 73, 86, 55, 97]
}
df = pd.DataFrame(data)

# 2. Calculate total marks
subjects = ["Python", "Java", "Maths", "Science", "English"]
df["Total"] = df[subjects].sum(axis=1)

# 3. Calculate percentage
df["Percentage"] = df["Total"] / 5

# 4. Assign grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"
df["Grade"] = df["Percentage"].apply(grade)
print("\nStudent Performance:")
print(df)

# 5. Calculate subject averages
averages = df[subjects].mean()
print("\nSubject Averages:")
print(averages)

# CHART 1: BAR CHART
plt.figure(figsize=(9, 5))
bars = plt.bar(
    subjects,
    averages,
    color=["blue", "green", "orange", "red", "purple"],
    label="Average Marks"
)

# Add value labels
for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        round(bar.get_height(), 2),
        ha="center"
    )
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# CHART 2: PIE CHART
grade_count = df["Grade"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1 if i == 0 else 0
             for i in range(len(grade_count))],
    startangle=90
)
plt.title("Student Grade Distribution")
plt.legend(grade_count.index, title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# CHART 3: HISTOGRAM
plt.figure(figsize=(8, 5))
plt.hist(
    df["Percentage"],
    bins=5,
    color="skyblue",
    edgecolor="black",
    label="Students"
)
plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")
plt.savefig("histogram.png", dpi=300)
plt.show()

# 6. Final summary
print("\n===== FINAL SUMMARY =====")
print("Total Students:", len(df))
print("Class Average:", round(df["Percentage"].mean(), 2))
print("\nGrade Distribution:")
print(grade_count)
print("\nAll 3 charts saved successfully!")
