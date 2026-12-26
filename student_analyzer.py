import pandas as pd
import matplotlib.pyplot as plt

print("Student Performance Analyzer Started!")
print("Pandas version:", pd.__version__)
print("Setup successful!")
# Load the Excel dataset
df = pd.read_excel("student_performance.xlsx")
# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check for duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())
# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing marks with the subject average
subjects = ["Maths", "Physics", "Chemistry"]

for subject in subjects:
    df[subject] = df[subject].fillna(df[subject].mean())

# Remove rows with missing student details
df = df.dropna(subset=["Student_ID", "Name"])

print("\nCleaned Dataset:")
print(df)

# Display the dataset
print(df)
# Calculate average marks of each student
df["Average"] = df[["Maths", "Physics", "Chemistry"]].mean(axis=1)

# Display student names and their averages
print(df[["Name", "Average"]])
# Find the student with the highest average
topper = df.loc[df["Average"].idxmax()]

print("\nTop Performing Student:")
print(topper["Name"])
print("Average Marks:", topper["Average"])

# Calculate the class average
class_average = df["Average"].mean()

print("\nClass Average:", round(class_average, 2))
# Create a professional bar chart
plt.figure(figsize=(10, 5))

bars = plt.bar(df["Name"], df["Average"])

plt.title("Student Average Performance")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")

plt.ylim(0, 105)
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Add average marks above each bar
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}",
        ha="center"
    )

plt.tight_layout()

# Save the graph
plt.savefig("student_average_chart.png", dpi=300)

print("Graph saved successfully!")

# Display the graph
plt.show()
# Subject-wise performance analysis

subjects = ["Maths", "Physics", "Chemistry"]

print("\nSubject-wise Average Marks:")

for subject in subjects:
    average = df[subject].mean()
    print(subject, ":", round(average, 2))

# Find the strongest and weakest subjects

subject_averages = df[subjects].mean()

strongest_subject = subject_averages.idxmax()
weakest_subject = subject_averages.idxmin()

print("\nStrongest Subject:", strongest_subject)
print("Weakest Subject:", weakest_subject)
plt.show()
# Subject-wise comparison chart

plt.figure(figsize=(8, 5))

subject_averages.plot(
    kind="bar",
    title="Average Performance by Subject",
    xlabel="Subjects",
    ylabel="Average Marks"
)

plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("subject_comparison.png", dpi=300)

print("Subject comparison chart saved!")