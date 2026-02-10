import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Step 1: Load the dataset
# -------------------------------
student_data = pd.read_csv("data/StudentsPerformance.csv")

# -------------------------------
# Step 2: Understand the dataset
# -------------------------------
print("\nDataset size (rows, columns):")
print(student_data.shape)

print("\nColumn names:")
print(student_data.columns)

print("\nBasic dataset information:")
print(student_data.info())

# -------------------------------
# Step 3: Data cleaning
# -------------------------------
print("\nChecking for missing values:")
print(student_data.isnull().sum())

# remove duplicate rows if present
student_data = student_data.drop_duplicates()

# -------------------------------
# Step 4: Feature creation
# -------------------------------
# total score of each student
student_data['total_score'] = (
    student_data['math score'] +
    student_data['reading score'] +
    student_data['writing score']
)

# average score of each student
student_data['average_score'] = student_data['total_score'] / 3

# -------------------------------
# Step 5: Overall analysis
# -------------------------------
print("\nAverage marks in each subject:")
print("Math:", round(student_data['math score'].mean(), 2))
print("Reading:", round(student_data['reading score'].mean(), 2))
print("Writing:", round(student_data['writing score'].mean(), 2))

print("\nStatistical summary of scores:")
print(student_data[['math score', 'reading score', 'writing score']].describe())

# -------------------------------
# Step 6: Top performers
# -------------------------------
top_students = student_data.sort_values(
    by='total_score',
    ascending=False
).head(5)

print("\nTop 5 students based on total score:")
print(top_students[['gender', 'math score', 'reading score',
                     'writing score', 'total_score']])

# -------------------------------
# Step 7: Comparative analysis
# -------------------------------
gender_wise_average = student_data.groupby('gender')[
    ['math score', 'reading score', 'writing score']
].mean()

print("\nGender-wise average scores:")
print(gender_wise_average)

# -------------------------------
# Step 8: Visualization
# -------------------------------
gender_wise_average.plot(kind='bar')
plt.title("Gender-wise Average Scores")
plt.xlabel("Gender")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.show()
